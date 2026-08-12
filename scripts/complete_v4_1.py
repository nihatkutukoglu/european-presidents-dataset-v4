"""Complete the V4.1 biography and office fields without fabricating values."""

from __future__ import annotations

import concurrent.futures
import json
import re
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/processed/european_presidential_terms_1926_2026_v4.csv"
OUTPUT = ROOT / "data/processed/european_presidential_terms_1926_2026_v4_1.csv"
BIO_OUT = ROOT / "data/research_v4/leader_biography_completion.csv"
MAP_OUT = ROOT / "data/research_v4/civil_service_occupation_mapping.csv"
AUDIT_OUT = ROOT / "data/audit_v4_1/biography_completion_review.csv"
CACHE = ROOT / "data/research_v4/wikidata_v4_1_cache.json"
API = "https://www.wikidata.org/w/api.php"
HEADERS = {"User-Agent": "EuropeanPresidentsDataset/4.1 (research dataset completion)"}
RETRIEVED_AT = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKD", str(value))
    value = "".join(c for c in value if not unicodedata.combining(c)).casefold()
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def api_get(params, attempts=4):
    params = {**params, "format": "json", "formatversion": 2}
    for attempt in range(attempts):
        try:
            response = requests.get(API, params=params, headers=HEADERS, timeout=40)
            response.raise_for_status()
            return response.json()
        except Exception:
            if attempt == attempts - 1:
                raise
            time.sleep(1.5 * (attempt + 1))


def search(name):
    payload = api_get({
        "action": "wbsearchentities", "search": name, "language": "en",
        "uselang": "en", "type": "item", "limit": 8,
    })
    return name, payload.get("search", [])


def chunks(values, size=45):
    values = list(values)
    for i in range(0, len(values), size):
        yield values[i:i + size]


def get_entities(qids, props="claims|labels"):
    result = {}
    for group in chunks(sorted(set(qids))):
        payload = api_get({
            "action": "wbgetentities", "ids": "|".join(group), "props": props,
            "languages": "en", "languagefallback": 1,
        })
        result.update({e["id"]: e for e in payload.get("entities", []) if "id" in e})
    return result


def sparql_get(endpoint, query, attempts=5):
    for attempt in range(attempts):
        response = requests.get(endpoint, params={"query": query, "format": "json"}, headers=HEADERS, timeout=90)
        if response.ok:
            return response.json()
        if attempt == attempts - 1:
            response.raise_for_status()
        time.sleep(2 * (attempt + 1))


def claim_values(entity, prop):
    out = []
    for claim in entity.get("claims", {}).get(prop, []):
        snak = claim.get("mainsnak", {})
        value = snak.get("datavalue", {}).get("value")
        if value is not None:
            out.append(value)
    return out


def birth_info(entity):
    values = claim_values(entity, "P569")
    if not values:
        return None, None
    value = values[0]
    raw = value.get("time", "")
    precision = value.get("precision", 0)
    match = re.match(r"^[+]?(\d{4,})-(\d{2})-(\d{2})T", raw)
    if not match:
        return None, None
    year, month, day = map(int, match.groups())
    exact = f"{year:04d}-{month:02d}-{day:02d}" if precision >= 11 else None
    return year, exact


def item_ids(entity, prop):
    return [v.get("id") for v in claim_values(entity, prop) if isinstance(v, dict) and v.get("id")]


def label(entity):
    labels = entity.get("labels", {})
    if "en" in labels:
        return labels["en"]["value"]
    if labels:
        return next(iter(labels.values()))["value"]
    return entity.get("id")


def build_biographies(leaders):
    endpoint = "https://query.wikidata.org/sparql"
    bindings = []
    for group in chunks(leaders.leader_name.unique(), 40):
        values = " ".join(json.dumps(str(name), ensure_ascii=False) + "@en" for name in group)
        query = """
        SELECT ?item ?name ?dob ?precision ?pobLabel ?citLabel WHERE {
          VALUES ?name { %s }
          { ?item rdfs:label ?name. } UNION { ?item skos:altLabel ?name. }
          OPTIONAL {
            ?item p:P569 ?birthStatement.
            ?birthStatement psv:P569 ?birthNode.
            ?birthNode wikibase:timeValue ?dob; wikibase:timePrecision ?precision.
          }
          OPTIONAL { ?item wdt:P19 ?pob. }
          OPTIONAL { ?item wdt:P27 ?cit. }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }""" % values
        bindings.extend(sparql_get(endpoint, query)["results"]["bindings"])

    # Reviewed aliases/transliterations that do not equal their current English labels.
    reviewed_qids = {
        "Enrico De Nicola": "Q1245", "Catherine Connolly": "Q5052598",
        "Francisco da Costa Gomes": "Q348880", "António Ramalho Eanes": "Q60114",
        "Spyros Kyprianou": "Q552389", "Georgios Vasiliou": "Q39180",
        "Glafkos Clerides": "Q317648", "Nicos Anastasiades": "Q2112764",
        "Nikos Christodoulides": "Q48905549", "Vincent Tabone": "Q167937",
        "Marie Louise Coleiro Preca": "Q6762928", "Ludvík Svoboda": "Q310000",
        "Václav Klaus": "Q57434", "Petar Stoyanov": "Q81215",
        "Nikolai Podgorny": "Q295781", "Ayaz Mutalibov": "Q355850",
        "Ilham Aliyev": "Q57371",
    }
    pair_values = " ".join(
        f"(wd:{qid} {json.dumps(name, ensure_ascii=False)}@en)" for name, qid in reviewed_qids.items()
    )
    reviewed_query = """
    SELECT ?item ?name ?dob ?precision ?pobLabel ?citLabel WHERE {
      VALUES (?item ?name) { %s }
      OPTIONAL {
        ?item p:P569 ?birthStatement.
        ?birthStatement psv:P569 ?birthNode.
        ?birthNode wikibase:timeValue ?dob; wikibase:timePrecision ?precision.
      }
      OPTIONAL { ?item wdt:P19 ?pob. }
      OPTIONAL { ?item wdt:P27 ?cit. }
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    }""" % pair_values
    bindings.extend(sparql_get(endpoint, reviewed_query)["results"]["bindings"])

    # Group result rows by supplied name and Q-id, then choose by existing birth year.
    candidates = {}
    for b in bindings:
        name = b["name"]["value"]
        qid = b["item"]["value"].rsplit("/", 1)[-1]
        key = (name, qid)
        item = candidates.setdefault(key, {"qid": qid, "birth": None, "precision": None, "places": [], "citizenships": []})
        if "dob" in b:
            item["birth"] = b["dob"]["value"][:10]
            item["precision"] = int(b.get("precision", {}).get("value", 0))
        if "pobLabel" in b and b["pobLabel"]["value"] not in item["places"]:
            item["places"].append(b["pobLabel"]["value"])
        if "citLabel" in b and b["citLabel"]["value"] not in item["citizenships"]:
            item["citizenships"].append(b["citLabel"]["value"])

    chosen = {}
    conflicts = set()
    for row in leaders.itertuples(index=False):
        options = [v for (name, _), v in candidates.items() if name == row.leader_name]
        known_year = None if pd.isna(row.birth_year) else int(row.birth_year)
        matching = [v for v in options if v["birth"] and int(v["birth"][:4]) == known_year] if known_year else []
        reviewed = candidates.get((row.leader_name, reviewed_qids.get(row.leader_name)))
        selected = reviewed or (matching[0] if len(matching) == 1 else (options[0] if len(options) == 1 else None))
        if selected and known_year and selected["birth"] and int(selected["birth"][:4]) != known_year:
            conflicts.add(row.leader_id)
        if selected:
            chosen[row.leader_id] = selected

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps({"retrieved_at": RETRIEVED_AT, "bindings": bindings}, ensure_ascii=False))
    rows = []
    for row in leaders.itertuples(index=False):
        item = chosen.get(row.leader_id)
        if item is None:
            rows.append({
                "leader_id": row.leader_id, "leader_name": row.leader_name,
                "birth_date": pd.NA, "place_of_birth": pd.NA, "nationality": pd.NA,
                "citizenship_raw": pd.NA, "source_name": pd.NA, "source_url": pd.NA,
                "retrieved_at": RETRIEVED_AT, "verification_status": "REVIEW_RECOMMENDED",
            })
            continue
        wikidata_year = int(item["birth"][:4]) if item["birth"] else None
        exact_birth = item["birth"] if item["birth"] and item["precision"] >= 11 else None
        places = item["places"]
        citizenships = item["citizenships"]
        status = "CONFLICTING" if row.leader_id in conflicts else (
            "VERIFIED" if pd.notna(row.birth_year) and wikidata_year == int(row.birth_year) else "SINGLE_SOURCE"
        )
        if status == "CONFLICTING":
            exact_birth = None
        rows.append({
            "leader_id": row.leader_id, "leader_name": row.leader_name,
            "birth_date": exact_birth or pd.NA,
            "place_of_birth": "; ".join(dict.fromkeys(places)) or pd.NA,
            "nationality": "; ".join(dict.fromkeys(citizenships)) or pd.NA,
            "citizenship_raw": "; ".join(dict.fromkeys(citizenships)) or pd.NA,
            "source_name": "Wikidata", "source_url": f"https://www.wikidata.org/wiki/{item['qid']}",
            "retrieved_at": RETRIEVED_AT, "verification_status": status,
        })
    return pd.DataFrame(rows)


def office_title(row):
    country, start, name = row.country, pd.Timestamp(row.term_start), row.leader_name
    if country == "Soviet Union":
        if name == "Mikhail Kalinin":
            title = "Chairman of the Central Executive Committee / Chairman of the Presidium of the Supreme Soviet of the Soviet Union"
        elif start < pd.Timestamp("1989-05-25"):
            title = "Chairman of the Presidium of the Supreme Soviet of the Soviet Union"
        elif start < pd.Timestamp("1990-03-15"):
            title = "Chairman of the Supreme Soviet of the Soviet Union"
        else:
            title = "President of the Soviet Union"
    elif country == "East Germany":
        title = "President of the German Democratic Republic" if start < pd.Timestamp("1960-09-12") else "Chairman of the State Council of the German Democratic Republic"
    elif country == "Yugoslavia (SFR)":
        title = "President of the Socialist Federal Republic of Yugoslavia" if start < pd.Timestamp("1980-05-04") else ("President of the Presidency of Yugoslavia" if name != "collective rotating presidency" else "Collective Presidency of Yugoslavia")
    elif country == "Bosnia and Herzegovina":
        title = "Chairman of the Presidency of Bosnia and Herzegovina"
    elif country == "Poland (People's Republic)":
        if start < pd.Timestamp("1952-11-20"):
            title = "President of the Republic of Poland"
        elif name == "Wojciech Jaruzelski":
            title = "Chairman of the Council of State / President of the Republic of Poland"
        else:
            title = "Chairman of the Council of State of Poland"
    elif country == "Hungary (People's Republic)":
        title = "Chairman of the Presidential Council of Hungary"
    elif country == "Romania (People's/Socialist Republic)":
        if name in ("Constantin Ion Parhon", "Ion Gheorghe Maurer"):
            title = "President of the Presidium of the Great National Assembly of Romania"
        elif name == "Nicolae Ceaușescu":
            title = "Chairman of the State Council / President of the Socialist Republic of Romania"
        else:
            title = "Chairman of the State Council of Romania"
    elif country == "Bulgaria (People's Republic)":
        title = "Chairman of the State Council of Bulgaria"
    elif country == "Albania (People's Socialist Republic)":
        title = "Chairman of the Presidium of the People's Assembly of Albania"
    elif country == "Germany (Nazi Germany)":
        title = "Führer and Reich Chancellor of Germany" if name == "Adolf Hitler" else "President of Germany"
    elif country == "Spain (Francoist State)":
        title = "Head of State of Spain"
    elif country in ("Germany", "West Germany"):
        title = "Federal President of Germany"
    elif country in ("Austria", "Austria (First Republic)"):
        title = "Federal President of Austria"
    elif country == "France":
        title = "President of the French Republic"
    elif country == "Italy":
        title = "President of the Italian Republic"
    elif country == "Ireland":
        title = "President of Ireland"
    elif country == "Czechoslovakia":
        title = "President of Czechoslovakia"
    elif country == "Serbia and Montenegro":
        title = "President of Serbia and Montenegro"
    elif country == "Greece (Military Junta)":
        title = "President of Greece"
    elif country == "Germany (Weimar Republic)":
        title = "President of Germany"
    else:
        clean_country = re.sub(r" \([^)]*\)$", "", country)
        title = f"President of {clean_country}"
    if bool(row.acting) or bool(row.interim):
        title = "Acting " + title[0].lower() + title[1:]
    return title


def civil_service_mapping(series):
    keys = ("civil servant", "diplomat", "public administrator", "government official", "prosecutor", "state administrator", "ministry official")
    rows = []
    for value in sorted(series.dropna().unique(), key=str.casefold):
        matches = [key for key in keys if key in value.casefold()]
        rows.append({
            "occupation_value": value,
            "civil_service_background": bool(matches),
            "rule_reason": "Matched explicit civil-service token(s): " + ", ".join(matches) if matches else "No explicit civil-service career token; political, elected, military, academic and private careers alone are excluded",
        })
    return pd.DataFrame(rows)


def main():
    original = pd.read_csv(INPUT, low_memory=False)
    leaders = original[["leader_id", "leader_name", "birth_year"]].drop_duplicates("leader_id")
    bio = build_biographies(leaders)
    BIO_OUT.parent.mkdir(parents=True, exist_ok=True)
    bio.to_csv(BIO_OUT, index=False)

    mapping = civil_service_mapping(original["primary_occupation"])
    mapping.to_csv(MAP_OUT, index=False)

    completed = original.copy()
    completed = completed.drop(columns=["birth_date", "place_of_birth", "nationality"], errors="ignore").merge(
        bio[["leader_id", "birth_date", "place_of_birth", "nationality"]], on="leader_id", how="left", validate="many_to_one"
    )
    completed["office_title"] = completed.apply(office_title, axis=1)
    completed["term_sequence_all"] = completed.sort_values("term_start").groupby(["leader_id", "country_id"]).cumcount().add(1).reindex(completed.index)
    completed["term_number"] = pd.NA
    normal = ~(completed["acting"].fillna(False) | completed["interim"].fillna(False))
    completed.loc[normal, "term_number"] = (
        completed.loc[normal].sort_values("term_start").groupby(["leader_id", "country_id"]).cumcount().add(1).reindex(completed.loc[normal].index)
    )
    flag_by_occ = mapping.set_index("occupation_value")["civil_service_background"]
    completed["civil_service_background"] = completed["primary_occupation"].map(flag_by_occ).astype("boolean")
    completed.to_csv(OUTPUT, index=False)

    issues = []
    bio_by_leader = bio.set_index("leader_id")
    duplicate_number_mask = completed["term_number"].notna() & completed.duplicated(
        ["leader_id", "country_id", "term_number"], keep=False
    )
    duplicate_id_mask = completed.duplicated("term_id", keep=False)
    historical_states = {"Soviet Union", "Czechoslovakia", "East Germany", "Yugoslavia (SFR)"}
    for row in completed.itertuples(index=False):
        birth = pd.to_datetime(row.birth_date, errors="coerce")
        start = pd.to_datetime(row.term_start, errors="coerce")
        reasons = []
        row_index = completed.index[completed["term_id"].eq(row.term_id)][0]
        if pd.notna(row.birth_date) and pd.isna(birth): reasons.append("impossible birth_date")
        if pd.notna(birth) and pd.notna(row.birth_year) and birth.year != int(row.birth_year): reasons.append("birth_date year != birth_year")
        if pd.notna(birth) and pd.notna(start) and birth > start: reasons.append("birth_date > term_start")
        if bio_by_leader.loc[row.leader_id, "verification_status"] in ("CONFLICTING", "REVIEW_RECOMMENDED"): reasons.append(str(bio_by_leader.loc[row.leader_id, "verification_status"]))
        if pd.isna(bio_by_leader.loc[row.leader_id, "source_url"]): reasons.append("leader without biography source")
        if duplicate_id_mask.loc[row_index]: reasons.append("duplicated term_id")
        if pd.isna(row.office_title): reasons.append("office_title missing")
        if pd.notna(row.term_number) and float(row.term_number) <= 0: reasons.append("term_number <= 0")
        if duplicate_number_mask.loc[row_index]: reasons.append("same leader/country duplicated term_number")
        if row.country in historical_states and pd.notna(row.nationality) and str(row.nationality).strip() == row.country:
            reasons.append("historical nationality equals dataset country (review only)")
        if pd.notna(row.civil_service_background) and bool(row.civil_service_background) and not bool(flag_by_occ.get(row.primary_occupation, False)):
            reasons.append("civil_service flag without mapping evidence")
        if reasons:
            issues.append({"term_id": row.term_id, "leader_id": row.leader_id, "leader_name": row.leader_name, "country": row.country, "issue_type": "; ".join(reasons), "source_url": bio_by_leader.loc[row.leader_id, "source_url"]})
    # One leader-level row when Wikidata lacks any of the requested biography fields.
    for row in bio.itertuples(index=False):
        missing = [c for c in ("birth_date", "place_of_birth", "nationality") if pd.isna(getattr(row, c))]
        if missing and not any(x.get("leader_id") == row.leader_id for x in issues):
            first = completed[completed.leader_id == row.leader_id].iloc[0]
            issues.append({"term_id": first.term_id, "leader_id": row.leader_id, "leader_name": row.leader_name, "country": first.country, "issue_type": "missing biography field(s): " + ", ".join(missing), "source_url": row.source_url})
    audit = pd.DataFrame(issues, columns=["term_id", "leader_id", "leader_name", "country", "issue_type", "source_url"])
    AUDIT_OUT.parent.mkdir(parents=True, exist_ok=True)
    audit.to_csv(AUDIT_OUT, index=False)

    print(json.dumps({
        "leaders": int(leaders.leader_id.nunique()), "shape": list(completed.shape),
        "statuses": bio.verification_status.value_counts().to_dict(),
        "manual_review_leaders": int(audit.leader_id.nunique()),
        "duplicate_term_id": int(completed.term_id.duplicated().sum()),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
