"""Read-only frozen-reader/source review. Never imports Titan repositories."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sqlite3

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R4 = ROOT.parent / "titan-repair-round4"
prior = {c["caseid"]: c for c in json.loads((R4 / "workers/sol-review/case-diagnoses.json").read_text())["cases"]}
labels = json.loads((ROOT / "run/evaluation/rubric-labels.json").read_text())["cases"]
misses = [c["caseid"] for c in labels if c["label"] != "yes"]

diagnoses = {
60: ("reference_attribute_gap", "Retailer and lavender scent are explicit; shampoo brand is not. R5 preserves that distinction."),
71: ("count_basis_and_role_uncertainty", "R5 counts three contextual projects and marks completed-project leadership as inferred. Explicit team leadership, sole ownership, completion and project leadership remain different count bases."),
86: ("event_overlap_and_year_uncertainty", "Four named/identifiable wedding candidates plus an unnamed cousin mention do not establish an exact distinct annual count; sister's year and overlap remain uncertain."),
89: ("event_identity_and_time_conflicts", "Five deduplicated recipe types are not a proved count of distinct baking occasions in the window. Repeated reports give inconsistent relative dates, and plans are not completed events."),
92: ("count_inclusion_boundary", "Five including the offered-on townhouse versus four other properties is an inclusion boundary; both are available. R5 states its inclusion basis."),
94: ("completed_activity_not_established", "The completed jog precedes the requested calendar week; a former yoga routine and restart intentions do not establish completed weekly hours."),
111: ("broader_authentic_evidence_than_reference_subset", "Five reported events include a separate music benefit. Amounts described as 'over' give a lower bound over8750, not an exact total; year of April benefit is unspecified."),
122: ("acquisition_relation_gap", "Two purchases/downloads are explicit. Signed Tame Impala vinyl ownership does not establish purchase/download or an album title, so a larger unconditional count is unsupported."),
134: ("broader_current_interest_evidence", "Later first-person application material supports broader reinforcement-learning/robotics/environmental AI interests. Medical-imaging exclusivity is not established. No new publication availability is verified."),
171: ("deadline_not_personal_event_date", "Paper submission is reported as past by May22; February1 is a conference deadline in reviewer context, not a dated personal submission."),
173: ("first_order_identity_gap", "HelloFresh's first-order40percent and an UberEats20percent order are explicit; the latter is not identified as the first UberEats order."),
186: ("reader_requested_quantity_and_unopened_operand", "The first full result and brief contain both200 balance and300 target. Reader opens only target and again reports total rather than remaining quantity. No save omission."),
216: ("reader_partial_list_treated_as_complete", "Earlier ongoing Wednesday yoga is retained and compiled; returned earlier weightlifting-session pointers lead to it. Reader opens later reminder and neighbors, probes 'class', then states three days without preserving the complementary routine gap."),
230: ("reader_identity_transfer", "Harvard is the first-conference venue and a thesis poster is described at a first conference; undergraduate-course-project identity is not established. R5 answers Harvard using an admitted inference."),
232: ("conflicting_estimates_rubric_regression", "R5 opens both old and later route-specific fare sources, reports40–50 under the original estimate and151–241 under later assistant estimates, and states uncertainty. This is materially similar to rubric-correct R4, not a demonstrated evidence regression."),
242: ("reader_wrong_interval_endpoint", "Both class and cake dates are opened and displayed in the first brief. R5 again computes class-to-reference26days, rather than class-to-cake21days, despite identifying cake as a separate event."),
255: ("evidence_use_recovered_chronology_still_conflicted", "R5 opens and includes the previously omitted Contemporary Art museum, both timing accounts and the separate gallery. Six reference museums are present; strict earliest ordering of the first two remains conflicted. All R5 calls are full detail; no repeated compact-expansion mistake."),
263: ("explicit_dates_disagree_with_reference_duration", "Explicit recovery January19 and tenth jog April10 support81days, not a15week duration. R5 calculates81days and reports approximate12weeks."),
267: ("same_day_user_duration_conflict", "Both user statements are original and compiled: startedtoday and about6weeksnow in the same Feb11 session. Tool acquisition is March4. Threeweeks and aboutnineweeks follow different conflicting reports; later conversational position alone does not prove correction. R5 chooses9 with caveat; no omission."),
293: ("reader_candidate_selection_with_event_ambiguity", "R5 opens Metropolitan attendance, the City/NaturalHistory chronology and the farm-stay crafting retreat, then selects the farm stay. Both Metropolitan and farm stay are Jan15,17days before reference; broad event identity remains ambiguous. This is no longer R4's unopened-Metropolitan pattern."),
294: ("completed_event_and_time_boundary", "Mountain-bike repair is completed but inconsistently dated. Road-bike servicing/upgrade discussion does not establish completed servicing on the requested weekend."),
301: ("companion_identity_not_established", "January museum account does not specify a companion. October's friend and February's father belong to other visits; neither proves a categorical answer for January."),
437: ("role_and_initial_state_boundary", "First Senior Software Engineer report says4 engineers; later says5. Manager title is not established. R5 chooses initial4 and discloses later5, which depends on resolving 'just started' against the reference premise."),
70: ("conditional_count_rubric_gain", "Two pickups are explicit; a separate original-boots return remains ambiguous after exchanged wording. R5 includes the conditional third item rather than establishing a new source fact."),
288: ("reference_object_mismatch_rubric_gain", "R5 leads with aunt and chandelier but explicitly says jewelry receipt is unverified. Original object remains a chandelier; rubric gain is not recovery of a jewelry-giver relation."),
303: ("genuine_evidence_use_recovery_without_changed_branch", "R5 retrieves the existing smoker claim using rough'bought', opens its source and answers smoker. Acquisition is confirmed; bought is a question-derived inference. None of its four searches has mixed fact/source hits, so new brief allocation branch never activates in this attempt."),
391: ("conflict_branch_framing_rubric_gain", "Six and laterfour cumulative wear reports both remain. R5 leads with six and preserves the laterfour conflict. This is not a newly established exact total."),
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def source_nodes(output):
    if not isinstance(output, dict):return []
    if "anchor" in output:
        return [output["anchor"], *output.get("neighbors", [])]
    return [output]

def review(cid):
    number = int(cid[-3:])
    target = ROOT / "run" / cid
    history = json.loads((target / "histories.json").read_text())
    answer = json.loads((target / "answer.json").read_text())
    rows = [json.loads(l) for l in (target / "tools.jsonl").read_text().splitlines()]
    searches, opens = [], []
    returned = {}
    opened_text = []
    for row in rows:
        args, output = row["args"], row.get("output", {})
        if args["action"] == "search":
            memories = output.get("memories", [])
            sources = [m for m in memories if m.get("result_kind") == "source_passage"]
            facts = [m for m in memories if m.get("result_kind") != "source_passage"]
            searches.append({"args": args, "memory_count": len(memories), "source_passage_count": len(sources),
                             "mixed_fact_source_branch_applicable": bool(sources and facts),
                             "source_passages_displayed_in_brief": len(re.findall(r"source passage · recorded", output.get("brief", ""))),
                             "brief": output.get("brief", ""), "scene_refs": output.get("scene_refs", []),
                             "memories": memories})
            pointers = []
            for m in memories:pointers.extend([m, *(m.get("evidence_refs") or [])])
            pointers.extend(output.get("scene_refs", []))
            for m in pointers:
                if m.get("scene_id"):returned.setdefault(m["scene_id"], []).append(args["query"])
        elif args["action"] == "scene":
            opens.append({"args": args, "opened": [{k: n.get(k) for k in ["scene_id", "recorded", "session_id", "selection", "truncated", "next_offset", "total_selected_chars"]} for n in source_nodes(output)]})
            opened_text.extend(n.get("text", "") for n in source_nodes(output))

    events = {e["event_id"] for e in prior.get(cid, {}).get("original_and_compiled_evidence", [])}
    events.update(c["event_id"] for c in answer.get("citations", []))
    if number in [232, 267]:
        relevant_sessions = [5,32] if number == 232 else [40,44]
        for i in relevant_sessions:
            for j,t in enumerate(history[i]["turns"]):
                if t["role"] == "user":events.add(f"e{i:04}_{j:04}")

    connection = sqlite3.connect((target / "home/out/memories/memory_store.db").resolve().as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    scene_rows = [dict(r) for r in connection.execute("SELECT scene_id,session_id,ts,messages_json,raw_events_json FROM scenes")]
    compiled = [dict(r) for r in connection.execute("SELECT id,text,scene_id,source_event_ids_json,subject,scope,attribute,event_date,event_start,event_end FROM memories")]
    connection.close()
    evidence = []
    for event in sorted(events):
        m = re.fullmatch(r"e(\d+)_(\d+)", event)
        i,j = map(int,m.groups())
        original = history[i]["turns"][j]
        saved_scenes = []
        for s in scene_rows:
            messages = json.loads(s["messages_json"])
            raw = json.loads(s["raw_events_json"])
            if any(x.get("event_id") == event and x.get("content") == original["content"] for x in messages) or any(x.get("event_id") == event and (x.get("payload") or {}).get("content") == original["content"] for x in raw):
                saved_scenes.append(s["scene_id"])
        owning = set(saved_scenes)
        records = [r for r in compiled if r["scene_id"] in owning]
        evidence.append({"event_id": event, "session_id": f"conversation{i:04}", "timestamp": history[i]["timestamp"],
                         "role": original["role"], "original": original["content"], "saved_scene_ids": saved_scenes,
                         "source_saved_verbatim": bool(saved_scenes),
                         "owning_scene_pointer_returned_by": sorted({q for s in saved_scenes for q in returned.get(s, [])}),
                         "event_opened": any(f"[{event} " in t for t in opened_text),
                         "compiled_records_in_owning_scenes": records})
    citations = []
    for c in answer.get("citations", []):
        quote = c.get("exact_quote", c.get("exact quote", ""))
        e = next(e for e in evidence if e["event_id"] == c["event_id"])
        citations.append({"scene_id": c["scene_id"], "event_id": c["event_id"], "quote": quote,
                          "matches_original": quote in e["original"], "owning_scene_saved_verbatim": c["scene_id"] in e["saved_scene_ids"],
                          "quote_in_opened_text": any(quote in t for t in opened_text)})
    kind, diagnosis = diagnoses[number]
    return {"caseid": cid, "question": json.loads((target/"question.json").read_text()), "official_rubric": "no" if cid in misses else "yes",
            "R5_source_label": "not_read_unfrozen", "diagnosis_kind": kind, "diagnosis": diagnosis,
            "new_verified_causal_extraction_omission": False, "replay_warranted": False,
            "answer": answer, "original_and_compiled_evidence": evidence, "search_trace": searches, "open_trace": opens,
            "independent_citation_checks": citations,
            "history_identical_to_R4": sha(target/"histories.json") == sha(R4/"run"/cid/"histories.json"),
            "input_sha256": {p: sha(target/p) for p in ["question.json", "histories.json", "answer.json", "tools.jsonl", "native-final-receipt.json"]}}

cases = [review(cid) for cid in misses]
gain_cases = [review(f"case-{n:03}") for n in [70,288,303,391]]
stats = Counter()
affected = set()
for target in sorted((ROOT/"run").glob("case-[0-9][0-9][0-9]")):
    for l in (target/"tools.jsonl").read_text().splitlines():
        r=json.loads(l)
        if r["args"]["action"] != "search":continue
        stats["search_calls"] += 1
        stats["detail_"+r["args"]["detail"]] += 1
        output=r.get("output", {})
        memories=output.get("memories", [])
        passages=[m for m in memories if m.get("result_kind") == "source_passage"]
        facts=[m for m in memories if m.get("result_kind") != "source_passage"]
        if passages and facts:
            stats["mixed_calls"] += 1
            affected.add(target.name)
            if "source passage · recorded" in output.get("brief", ""):stats["mixed_calls_displaying_source"] += 1
            else:stats["mixed_calls_without_displayed_source"] += 1
        if r["args"]["detail"] == "compact":
            if passages:stats["compact_calls_with_source"] += 1
            if passages and facts:stats["compact_calls_mixed"] += 1

result = {"scope": "All23frozenR5rubricmisses plus4rubricgains. Original histories, saved scenes and compiled memories checked using SQLiteURI mode=ro only. No Titan repository imports, readers, providers, judges, scores, stores or native outputs changed. No source audit outputs or labels read.",
          "official_rubric": {"correct":477,"n":500,"percent":95.4,"target_correct":488,"best_prior_R2":477,"R4":475,"format_recovered_cases":[]},
          "cases": cases, "rubric_gain_review": gain_cases,
          "actual_frozen_tool_brief_inventory": {**dict(stats), "cases_with_mixed_calls":len(affected)},
          "verification": {"all_reviewed_histories_identical_to_R4":all(c["history_identical_to_R4"] for c in cases+gain_cases),
                           "reviewed_cases":len(cases), "gain_cases":len(gain_cases),
                           "source_events_checked":sum(len(c["original_and_compiled_evidence"]) for c in cases+gain_cases),
                           "citations_checked":sum(len(c["independent_citation_checks"]) for c in cases+gain_cases),
                           "failed_citation_checks":[{"caseid":c["caseid"],**x} for c in cases+gain_cases for x in c["independent_citation_checks"] if not all(x[k] for k in ["matches_original","owning_scene_saved_verbatim","quote_in_opened_text"])]}}
(HERE/"case-diagnoses.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"verification":result["verification"],"inventory":result["actual_frozen_tool_brief_inventory"]},indent=2))
