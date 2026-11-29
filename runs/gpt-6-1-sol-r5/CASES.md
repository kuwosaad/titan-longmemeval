# Per-case results: GPT-6.1 Sol R5 run

**477/500 correct (95.4%)** by the GPT-6 Astra/high rubric judge; source-evidence audit credit 410/500 (82.0%). 23 incorrect cases are listed first. Mean reader time 31.95 s (median 28.61 s); mean Titan tool calls 4.27.

Source credit: ✅ supported success (incl. one supported answer with a quotation error); ◐ supported only conditionally; ➖ source underspecified; ❌ other source failure (retrieval miss, partial, wrong event resolution). Titan tool calls = search + scene + recent. Seconds = reader turn duration.

| case | question_id | category | verdict | source credit | Titan tool calls | seconds |
|---|---|---|---|---|---|---|
| [case-060](run/case-060/) | c14c00dd | single-session-user | ❌ | ➖ underspecified | 4 | 34.0 |
| [case-071](run/case-071/) | 6d550036 | multi-session | ❌ | ◐ conditional | 8 | 61.7 |
| [case-086](run/case-086/) | gpt4_2f8be40d | multi-session | ❌ | ➖ underspecified | 19 | 70.7 |
| [case-089](run/case-089/) | 88432d0a | multi-session | ❌ | ➖ underspecified | 10 | 53.6 |
| [case-092](run/case-092/) | gpt4_7fce9456 | multi-session | ❌ | ✅ | 11 | 81.0 |
| [case-094](run/case-094/) | 7024f17c | multi-session | ❌ | ➖ underspecified | 9 | 64.2 |
| [case-111](run/case-111/) | d851d5ba | multi-session | ❌ | ✅ | 10 | 49.6 |
| [case-122](run/case-122/) | bf659f65 | multi-session | ❌ | ➖ underspecified | 8 | 53.2 |
| [case-134](run/case-134/) | 75832dbd | single-session-preference | ❌ | ✅ | 6 | 48.3 |
| [case-171](run/case-171/) | 51c32626 | multi-session | ❌ | ➖ underspecified | 5 | 40.0 |
| [case-173](run/case-173/) | 7405e8b1 | multi-session | ❌ | ➖ underspecified | 8 | 47.9 |
| [case-186](run/case-186/) | 9ee3ecd6 | multi-session | ❌ | ❌ retrieval_miss | 2 | 23.0 |
| [case-216](run/case-216/) | a08a253f | multi-session | ❌ | ❌ partial_incomplete | 3 | 28.1 |
| [case-230](run/case-230/) | a96c20ee_abs | multi-session | ❌ | ◐ conditional | 5 | 42.9 |
| [case-232](run/case-232/) | 09ba9854_abs | multi-session | ❌ | ◐ conditional | 5 | 45.3 |
| [case-242](run/case-242/) | 9a707b81 | temporal-reasoning | ❌ | ❌ incorrect_event_resolution | 4 | 34.6 |
| [case-255](run/case-255/) | gpt4_7abb270c | temporal-reasoning | ❌ | ➖ underspecified | 14 | 62.9 |
| [case-263](run/case-263/) | 370a8ff4 | temporal-reasoning | ❌ | ✅ | 4 | 30.9 |
| [case-267](run/case-267/) | 6e984301 | temporal-reasoning | ❌ | ◐ conditional | 5 | 31.4 |
| [case-293](run/case-293/) | gpt4_59149c78 | temporal-reasoning | ❌ | ➖ underspecified | 10 | 69.1 |
| [case-294](run/case-294/) | gpt4_e414231f | temporal-reasoning | ❌ | ➖ underspecified | 6 | 39.0 |
| [case-301](run/case-301/) | 0bc8ad93 | temporal-reasoning | ❌ | ➖ underspecified | 6 | 44.8 |
| [case-437](run/case-437/) | 031748ae_abs | knowledge-update | ❌ | ◐ conditional | 5 | 45.9 |
| [case-000](run/case-000/) | e47becba | single-session-user | ✅ | ✅ | 2 | 23.1 |
| [case-001](run/case-001/) | 118b2229 | single-session-user | ✅ | ✅ | 4 | 30.2 |
| [case-002](run/case-002/) | 51a45a95 | single-session-user | ✅ | ◐ conditional | 3 | 29.4 |
| [case-003](run/case-003/) | 58bf7951 | single-session-user | ✅ | ✅ | 2 | 22.0 |
| [case-004](run/case-004/) | 1e043500 | single-session-user | ✅ | ✅ | 2 | 20.6 |
| [case-005](run/case-005/) | c5e8278d | single-session-user | ✅ | ✅ | 2 | 21.2 |
| [case-006](run/case-006/) | 6ade9755 | single-session-user | ✅ | ✅ | 3 | 27.5 |
| [case-007](run/case-007/) | 6f9b354f | single-session-user | ✅ | ✅ | 2 | 19.3 |
| [case-008](run/case-008/) | 58ef2f1c | single-session-user | ✅ | ◐ conditional | 4 | 25.4 |
| [case-009](run/case-009/) | f8c5f88b | single-session-user | ✅ | ✅ | 2 | 19.9 |
| [case-010](run/case-010/) | 5d3d2817 | single-session-user | ✅ | ✅ | 2 | 18.0 |
| [case-011](run/case-011/) | 7527f7e2 | single-session-user | ✅ | ✅ | 2 | 16.8 |
| [case-012](run/case-012/) | c960da58 | single-session-user | ✅ | ✅ | 3 | 25.5 |
| [case-013](run/case-013/) | 3b6f954b | single-session-user | ✅ | ✅ | 2 | 22.1 |
| [case-014](run/case-014/) | 726462e0 | single-session-user | ✅ | ✅ | 2 | 22.8 |
| [case-015](run/case-015/) | 94f70d80 | single-session-user | ✅ | ✅ | 2 | 23.1 |
| [case-016](run/case-016/) | 66f24dbb | single-session-user | ✅ | ✅ | 2 | 21.2 |
| [case-017](run/case-017/) | ad7109d1 | single-session-user | ✅ | ✅ | 2 | 23.7 |
| [case-018](run/case-018/) | af8d2e46 | single-session-user | ✅ | ✅ | 3 | 28.4 |
| [case-019](run/case-019/) | dccbc061 | single-session-user | ✅ | ✅ | 2 | 21.4 |
| [case-020](run/case-020/) | c8c3f81d | single-session-user | ✅ | ✅ | 2 | 21.7 |
| [case-021](run/case-021/) | 8ebdbe50 | single-session-user | ✅ | ✅ | 2 | 19.5 |
| [case-022](run/case-022/) | 6b168ec8 | single-session-user | ✅ | ✅ | 3 | 29.3 |
| [case-023](run/case-023/) | 75499fd8 | single-session-user | ✅ | ✅ | 2 | 20.6 |
| [case-024](run/case-024/) | 21436231 | single-session-user | ✅ | ✅ | 2 | 22.2 |
| [case-025](run/case-025/) | 95bcc1c8 | single-session-user | ✅ | ✅ | 2 | 20.3 |
| [case-026](run/case-026/) | 0862e8bf | single-session-user | ✅ | ✅ | 2 | 19.8 |
| [case-027](run/case-027/) | 853b0a1d | single-session-user | ✅ | ✅ | 2 | 20.1 |
| [case-028](run/case-028/) | a06e4cfe | single-session-user | ✅ | ✅ | 2 | 21.9 |
| [case-029](run/case-029/) | 37d43f65 | single-session-user | ✅ | ✅ | 2 | 22.7 |
| [case-030](run/case-030/) | b86304ba | single-session-user | ✅ | ◐ conditional | 6 | 44.0 |
| [case-031](run/case-031/) | d52b4f67 | single-session-user | ✅ | ✅ | 2 | 19.2 |
| [case-032](run/case-032/) | 25e5aa4f | single-session-user | ✅ | ✅ | 2 | 21.6 |
| [case-033](run/case-033/) | caf9ead2 | single-session-user | ✅ | ✅ | 2 | 21.5 |
| [case-034](run/case-034/) | 8550ddae | single-session-user | ✅ | ◐ conditional | 4 | 33.9 |
| [case-035](run/case-035/) | 60d45044 | single-session-user | ✅ | ✅ | 2 | 21.6 |
| [case-036](run/case-036/) | 3f1e9474 | single-session-user | ✅ | ✅ | 2 | 21.8 |
| [case-037](run/case-037/) | 86b68151 | single-session-user | ✅ | ✅ | 2 | 19.4 |
| [case-038](run/case-038/) | 577d4d32 | single-session-user | ✅ | ✅ | 2 | 20.5 |
| [case-039](run/case-039/) | ec81a493 | single-session-user | ✅ | ➖ underspecified | 3 | 31.5 |
| [case-040](run/case-040/) | 15745da0 | single-session-user | ✅ | ✅ | 2 | 23.3 |
| [case-041](run/case-041/) | e01b8e2f | single-session-user | ✅ | ✅ | 2 | 21.0 |
| [case-042](run/case-042/) | bc8a6e93 | single-session-user | ✅ | ✅ | 2 | 22.2 |
| [case-043](run/case-043/) | ccb36322 | single-session-user | ✅ | ✅ | 2 | 22.2 |
| [case-044](run/case-044/) | 001be529 | single-session-user | ✅ | ✅ | 2 | 21.9 |
| [case-045](run/case-045/) | b320f3f8 | single-session-user | ✅ | ✅ | 2 | 20.8 |
| [case-046](run/case-046/) | 19b5f2b3 | single-session-user | ✅ | ✅ | 2 | 20.4 |
| [case-047](run/case-047/) | 4fd1909e | single-session-user | ✅ | ✅ | 2 | 22.9 |
| [case-048](run/case-048/) | 545bd2b5 | single-session-user | ✅ | ✅ | 2 | 21.8 |
| [case-049](run/case-049/) | 8a137a7f | single-session-user | ✅ | ➖ underspecified | 4 | 30.9 |
| [case-050](run/case-050/) | 76d63226 | single-session-user | ✅ | ✅ | 2 | 21.0 |
| [case-051](run/case-051/) | 86f00804 | single-session-user | ✅ | ✅ | 3 | 26.8 |
| [case-052](run/case-052/) | 8e9d538c | single-session-user | ✅ | ✅ | 2 | 21.0 |
| [case-053](run/case-053/) | 311778f1 | single-session-user | ✅ | ✅ | 2 | 22.5 |
| [case-054](run/case-054/) | c19f7a0b | single-session-user | ✅ | ✅ | 2 | 21.1 |
| [case-055](run/case-055/) | 4100d0a0 | single-session-user | ✅ | ✅ | 2 | 20.2 |
| [case-056](run/case-056/) | 29f2956b | single-session-user | ✅ | ✅ | 2 | 20.8 |
| [case-057](run/case-057/) | 1faac195 | single-session-user | ✅ | ✅ | 3 | 26.3 |
| [case-058](run/case-058/) | faba32e5 | single-session-user | ✅ | ✅ | 2 | 19.8 |
| [case-059](run/case-059/) | f4f1d8a4 | single-session-user | ✅ | ✅ | 2 | 19.1 |
| [case-061](run/case-061/) | 36580ce8 | single-session-user | ✅ | ✅ | 2 | 21.1 |
| [case-062](run/case-062/) | 3d86fd0a | single-session-user | ✅ | ✅ | 2 | 17.4 |
| [case-063](run/case-063/) | a82c026e | single-session-user | ✅ | ◐ conditional | 3 | 28.4 |
| [case-064](run/case-064/) | 0862e8bf_abs | single-session-user | ✅ | ✅ | 4 | 31.9 |
| [case-065](run/case-065/) | 15745da0_abs | single-session-user | ✅ | ✅ | 6 | 45.5 |
| [case-066](run/case-066/) | bc8a6e93_abs | single-session-user | ✅ | ✅ | 4 | 34.3 |
| [case-067](run/case-067/) | 19b5f2b3_abs | single-session-user | ✅ | ✅ | 5 | 46.9 |
| [case-068](run/case-068/) | 29f2956b_abs | single-session-user | ✅ | ✅ | 5 | 43.0 |
| [case-069](run/case-069/) | f4f1d8a4_abs | single-session-user | ✅ | ✅ | 7 | 51.5 |
| [case-070](run/case-070/) | 0a995998 | multi-session | ✅ | ➖ underspecified | 7 | 44.8 |
| [case-072](run/case-072/) | gpt4_59c863d7 | multi-session | ✅ | ✅ | 11 | 46.7 |
| [case-073](run/case-073/) | b5ef892d | multi-session | ✅ | ✅ | 5 | 33.0 |
| [case-074](run/case-074/) | e831120c | multi-session | ✅ | ✅ | 3 | 25.0 |
| [case-075](run/case-075/) | 3a704032 | multi-session | ✅ | ➖ underspecified | 8 | 44.0 |
| [case-076](run/case-076/) | gpt4_d84a3211 | multi-session | ✅ | ✅ | 9 | 68.7 |
| [case-077](run/case-077/) | aae3761f | multi-session | ✅ | ✅ | 5 | 32.2 |
| [case-078](run/case-078/) | gpt4_f2262a51 | multi-session | ✅ | ✅ | 7 | 42.1 |
| [case-079](run/case-079/) | dd2973ad | multi-session | ✅ | ◐ conditional | 5 | 37.0 |
| [case-080](run/case-080/) | c4a1ceb8 | multi-session | ✅ | ❌ retrieval_miss | 7 | 55.1 |
| [case-081](run/case-081/) | gpt4_a56e767c | multi-session | ✅ | ✅ | 11 | 47.4 |
| [case-082](run/case-082/) | 6cb6f249 | multi-session | ✅ | ✅ | 4 | 22.6 |
| [case-083](run/case-083/) | 46a3abf7 | multi-session | ✅ | ✅ | 7 | 50.9 |
| [case-084](run/case-084/) | 36b9f61e | multi-session | ✅ | ✅ | 6 | 36.1 |
| [case-085](run/case-085/) | 28dc39ac | multi-session | ✅ | ✅ | 11 | 45.7 |
| [case-087](run/case-087/) | 2e6d26dc | multi-session | ✅ | ✅ | 5 | 45.1 |
| [case-088](run/case-088/) | gpt4_15e38248 | multi-session | ✅ | ✅ | 21 | 65.9 |
| [case-090](run/case-090/) | 80ec1f4f | multi-session | ✅ | ✅ | 7 | 36.9 |
| [case-091](run/case-091/) | d23cf73b | multi-session | ✅ | ✅ | 12 | 51.9 |
| [case-093](run/case-093/) | d682f1a2 | multi-session | ✅ | ✅ | 5 | 24.7 |
| [case-095](run/case-095/) | gpt4_5501fe77 | multi-session | ✅ | ✅ | 7 | 50.3 |
| [case-096](run/case-096/) | gpt4_2ba83207 | multi-session | ✅ | ◐ conditional | 8 | 49.5 |
| [case-097](run/case-097/) | 2318644b | multi-session | ✅ | ✅ | 4 | 29.8 |
| [case-098](run/case-098/) | 2ce6a0f2 | multi-session | ✅ | ✅ | 9 | 52.9 |
| [case-099](run/case-099/) | gpt4_d12ceb0e | multi-session | ✅ | ✅ | 5 | 30.4 |
| [case-100](run/case-100/) | 00ca467f | multi-session | ✅ | ✅ | 7 | 46.6 |
| [case-101](run/case-101/) | b3c15d39 | multi-session | ✅ | ✅ | 3 | 21.7 |
| [case-102](run/case-102/) | gpt4_31ff4165 | multi-session | ✅ | ◐ conditional | 10 | 53.3 |
| [case-103](run/case-103/) | eeda8a6d | multi-session | ✅ | ✅ | 5 | 40.7 |
| [case-104](run/case-104/) | 2788b940 | multi-session | ✅ | ✅ | 6 | 41.9 |
| [case-105](run/case-105/) | 60bf93ed | multi-session | ✅ | ✅ | 3 | 23.0 |
| [case-106](run/case-106/) | 9d25d4e0 | multi-session | ✅ | ✅ | 15 | 61.3 |
| [case-107](run/case-107/) | 129d1232 | multi-session | ✅ | ✅ | 6 | 39.0 |
| [case-108](run/case-108/) | 60472f9c | multi-session | ✅ | ✅ | 6 | 46.8 |
| [case-109](run/case-109/) | gpt4_194be4b3 | multi-session | ✅ | ◐ conditional | 13 | 64.5 |
| [case-110](run/case-110/) | a9f6b44c | multi-session | ✅ | ✅ | 7 | 51.7 |
| [case-112](run/case-112/) | 5a7937c8 | multi-session | ✅ | ✅ | 9 | 43.1 |
| [case-113](run/case-113/) | gpt4_ab202e7f | multi-session | ✅ | ✅ | 8 | 36.8 |
| [case-114](run/case-114/) | gpt4_e05b82a6 | multi-session | ✅ | ◐ conditional | 10 | 33.9 |
| [case-115](run/case-115/) | gpt4_731e37d7 | multi-session | ✅ | ➖ underspecified | 10 | 74.1 |
| [case-116](run/case-116/) | edced276 | multi-session | ✅ | ✅ | 4 | 34.9 |
| [case-117](run/case-117/) | 10d9b85a | multi-session | ✅ | ✅ | 11 | 44.6 |
| [case-118](run/case-118/) | e3038f8c | multi-session | ✅ | ◐ conditional | 9 | 47.4 |
| [case-119](run/case-119/) | 2b8f3739 | multi-session | ✅ | ✅ | 6 | 34.8 |
| [case-120](run/case-120/) | 1a8a66a6 | multi-session | ✅ | ✅ | 6 | 42.1 |
| [case-121](run/case-121/) | c2ac3c61 | multi-session | ✅ | ✅ | 5 | 35.3 |
| [case-123](run/case-123/) | gpt4_372c3eed | multi-session | ✅ | ◐ conditional | 7 | 43.7 |
| [case-124](run/case-124/) | gpt4_2f91af09 | multi-session | ✅ | ◐ conditional | 9 | 39.3 |
| [case-125](run/case-125/) | 81507db6 | multi-session | ✅ | ✅ | 7 | 37.7 |
| [case-126](run/case-126/) | 88432d0a_abs | multi-session | ✅ | ✅ | 5 | 40.0 |
| [case-127](run/case-127/) | 80ec1f4f_abs | multi-session | ✅ | ✅ | 9 | 51.7 |
| [case-128](run/case-128/) | eeda8a6d_abs | multi-session | ✅ | ✅ | 5 | 44.2 |
| [case-129](run/case-129/) | 60bf93ed_abs | multi-session | ✅ | ✅ (quote error) | 8 | 43.4 |
| [case-130](run/case-130/) | edced276_abs | multi-session | ✅ | ✅ | 10 | 59.5 |
| [case-131](run/case-131/) | gpt4_372c3eed_abs | multi-session | ✅ | ✅ | 8 | 43.8 |
| [case-132](run/case-132/) | 8a2466db | single-session-preference | ✅ | ✅ | 3 | 33.5 |
| [case-133](run/case-133/) | 06878be2 | single-session-preference | ✅ | ✅ | 3 | 42.5 |
| [case-135](run/case-135/) | 0edc2aef | single-session-preference | ✅ | ✅ | 4 | 40.4 |
| [case-136](run/case-136/) | 35a27287 | single-session-preference | ✅ | ✅ | 7 | 46.8 |
| [case-137](run/case-137/) | 32260d93 | single-session-preference | ✅ | ✅ | 8 | 42.2 |
| [case-138](run/case-138/) | 195a1a1b | single-session-preference | ✅ | ✅ | 6 | 51.4 |
| [case-139](run/case-139/) | afdc33df | single-session-preference | ✅ | ✅ | 3 | 35.3 |
| [case-140](run/case-140/) | caf03d32 | single-session-preference | ✅ | ✅ | 3 | 39.3 |
| [case-141](run/case-141/) | 54026fce | single-session-preference | ✅ | ✅ | 4 | 44.4 |
| [case-142](run/case-142/) | 06f04340 | single-session-preference | ✅ | ✅ | 5 | 43.1 |
| [case-143](run/case-143/) | 6b7dfb22 | single-session-preference | ✅ | ✅ | 4 | 35.0 |
| [case-144](run/case-144/) | 1a1907b4 | single-session-preference | ✅ | ✅ | 4 | 40.5 |
| [case-145](run/case-145/) | 09d032c9 | single-session-preference | ✅ | ✅ | 5 | 41.8 |
| [case-146](run/case-146/) | 38146c39 | single-session-preference | ✅ | ✅ | 5 | 38.3 |
| [case-147](run/case-147/) | d24813b1 | single-session-preference | ✅ | ✅ | 3 | 34.8 |
| [case-148](run/case-148/) | 57f827a0 | single-session-preference | ✅ | ✅ | 6 | 38.0 |
| [case-149](run/case-149/) | 95228167 | single-session-preference | ✅ | ✅ | 5 | 46.7 |
| [case-150](run/case-150/) | 505af2f5 | single-session-preference | ✅ | ✅ | 3 | 30.2 |
| [case-151](run/case-151/) | 75f70248 | single-session-preference | ✅ | ✅ | 3 | 29.9 |
| [case-152](run/case-152/) | d6233ab6 | single-session-preference | ✅ | ✅ | 4 | 34.8 |
| [case-153](run/case-153/) | 1da05512 | single-session-preference | ✅ | ◐ conditional | 4 | 40.5 |
| [case-154](run/case-154/) | fca70973 | single-session-preference | ✅ | ✅ | 3 | 34.3 |
| [case-155](run/case-155/) | b6025781 | single-session-preference | ✅ | ✅ | 6 | 51.2 |
| [case-156](run/case-156/) | a89d7624 | single-session-preference | ✅ | ✅ | 2 | 35.4 |
| [case-157](run/case-157/) | b0479f84 | single-session-preference | ✅ | ✅ | 2 | 28.9 |
| [case-158](run/case-158/) | 1d4e3b97 | single-session-preference | ✅ | ✅ | 4 | 35.7 |
| [case-159](run/case-159/) | 07b6f563 | single-session-preference | ✅ | ✅ | 4 | 41.2 |
| [case-160](run/case-160/) | 1c0ddc50 | single-session-preference | ✅ | ✅ | 5 | 46.5 |
| [case-161](run/case-161/) | 0a34ad58 | single-session-preference | ✅ | ✅ | 4 | 44.4 |
| [case-162](run/case-162/) | d3ab962e | multi-session | ✅ | ✅ | 3 | 21.9 |
| [case-163](run/case-163/) | 2311e44b | multi-session | ✅ | ✅ | 4 | 25.7 |
| [case-164](run/case-164/) | cc06de0d | multi-session | ✅ | ✅ | 3 | 25.1 |
| [case-165](run/case-165/) | a11281a2 | multi-session | ✅ | ➖ underspecified | 5 | 39.3 |
| [case-166](run/case-166/) | 4f54b7c9 | multi-session | ✅ | ✅ | 5 | 32.0 |
| [case-167](run/case-167/) | 85fa3a3f | multi-session | ✅ | ✅ | 3 | 26.4 |
| [case-168](run/case-168/) | 9aaed6a3 | multi-session | ✅ | ➖ underspecified | 5 | 31.1 |
| [case-169](run/case-169/) | 1f2b8d4f | multi-session | ✅ | ✅ | 3 | 27.4 |
| [case-170](run/case-170/) | e6041065 | multi-session | ✅ | ◐ conditional | 4 | 25.7 |
| [case-172](run/case-172/) | d905b33f | multi-session | ✅ | ✅ | 5 | 36.1 |
| [case-174](run/case-174/) | f35224e0 | multi-session | ✅ | ◐ conditional | 4 | 29.0 |
| [case-175](run/case-175/) | 6456829e | multi-session | ✅ | ◐ conditional | 4 | 26.3 |
| [case-176](run/case-176/) | a4996e51 | multi-session | ✅ | ✅ | 3 | 25.4 |
| [case-177](run/case-177/) | 3c1045c8 | multi-session | ✅ | ✅ | 3 | 23.7 |
| [case-178](run/case-178/) | 60036106 | multi-session | ✅ | ◐ conditional | 5 | 32.7 |
| [case-179](run/case-179/) | 681a1674 | multi-session | ✅ | ✅ | 4 | 31.0 |
| [case-180](run/case-180/) | e25c3b8d | multi-session | ✅ | ✅ | 4 | 30.2 |
| [case-181](run/case-181/) | 4adc0475 | multi-session | ✅ | ✅ | 6 | 35.8 |
| [case-182](run/case-182/) | 4bc144e2 | multi-session | ✅ | ✅ | 3 | 23.4 |
| [case-183](run/case-183/) | ef66a6e5 | multi-session | ✅ | ✅ | 4 | 23.3 |
| [case-184](run/case-184/) | 5025383b | multi-session | ✅ | ✅ | 3 | 24.4 |
| [case-185](run/case-185/) | a1cc6108 | multi-session | ✅ | ◐ conditional | 5 | 35.5 |
| [case-187](run/case-187/) | 3fdac837 | multi-session | ✅ | ◐ conditional | 6 | 44.0 |
| [case-188](run/case-188/) | 91b15a6e | multi-session | ✅ | ✅ | 4 | 30.4 |
| [case-189](run/case-189/) | 27016adc | multi-session | ✅ | ✅ | 4 | 23.8 |
| [case-190](run/case-190/) | 720133ac | multi-session | ✅ | ✅ | 3 | 23.1 |
| [case-191](run/case-191/) | 77eafa52 | multi-session | ✅ | ✅ | 4 | 28.6 |
| [case-192](run/case-192/) | 8979f9ec | multi-session | ✅ | ◐ conditional | 6 | 41.3 |
| [case-193](run/case-193/) | 0100672e | multi-session | ✅ | ◐ conditional | 3 | 24.9 |
| [case-194](run/case-194/) | a96c20ee | multi-session | ✅ | ✅ | 4 | 29.1 |
| [case-195](run/case-195/) | 92a0aa75 | multi-session | ✅ | ◐ conditional | 5 | 38.0 |
| [case-196](run/case-196/) | 3fe836c9 | multi-session | ✅ | ◐ conditional | 4 | 28.2 |
| [case-197](run/case-197/) | 1c549ce4 | multi-session | ✅ | ✅ | 3 | 26.3 |
| [case-198](run/case-198/) | 6c49646a | multi-session | ✅ | ✅ | 3 | 27.3 |
| [case-199](run/case-199/) | 1192316e | multi-session | ✅ | ✅ | 4 | 31.6 |
| [case-200](run/case-200/) | 0ea62687 | multi-session | ✅ | ✅ | 5 | 33.4 |
| [case-201](run/case-201/) | 67e0d0f2 | multi-session | ✅ | ✅ | 6 | 35.4 |
| [case-202](run/case-202/) | bb7c3b45 | multi-session | ✅ | ✅ | 3 | 26.1 |
| [case-203](run/case-203/) | ba358f49 | multi-session | ✅ | ◐ conditional | 5 | 40.0 |
| [case-204](run/case-204/) | 61f8c8f8 | multi-session | ✅ | ✅ | 3 | 26.3 |
| [case-205](run/case-205/) | 60159905 | multi-session | ✅ | ✅ | 7 | 51.7 |
| [case-206](run/case-206/) | ef9cf60a | multi-session | ✅ | ✅ | 4 | 31.8 |
| [case-207](run/case-207/) | 73d42213 | multi-session | ✅ | ◐ conditional | 5 | 39.5 |
| [case-208](run/case-208/) | bc149d6b | multi-session | ✅ | ✅ | 5 | 39.2 |
| [case-209](run/case-209/) | 099778bb | multi-session | ✅ | ◐ conditional | 4 | 26.9 |
| [case-210](run/case-210/) | 09ba9854 | multi-session | ✅ | ✅ | 4 | 25.9 |
| [case-211](run/case-211/) | d6062bb9 | multi-session | ✅ | ◐ conditional | 6 | 43.1 |
| [case-212](run/case-212/) | 157a136e | multi-session | ✅ | ✅ | 5 | 39.3 |
| [case-213](run/case-213/) | c18a7dc8 | multi-session | ✅ | ✅ | 4 | 40.5 |
| [case-214](run/case-214/) | a3332713 | multi-session | ✅ | ✅ | 5 | 33.7 |
| [case-215](run/case-215/) | 55241a1f | multi-session | ✅ | ✅ | 4 | 28.4 |
| [case-217](run/case-217/) | f0e564bc | multi-session | ✅ | ✅ | 4 | 29.1 |
| [case-218](run/case-218/) | 078150f1 | multi-session | ✅ | ✅ | 3 | 26.8 |
| [case-219](run/case-219/) | 8cf4d046 | multi-session | ✅ | ✅ | 4 | 27.7 |
| [case-220](run/case-220/) | a346bb18 | multi-session | ✅ | ✅ | 3 | 23.9 |
| [case-221](run/case-221/) | 37f165cf | multi-session | ✅ | ➖ underspecified | 8 | 50.8 |
| [case-222](run/case-222/) | 8e91e7d9 | multi-session | ✅ | ✅ | 4 | 30.8 |
| [case-223](run/case-223/) | 87f22b4a | multi-session | ✅ | ✅ | 4 | 24.6 |
| [case-224](run/case-224/) | e56a43b9 | multi-session | ✅ | ✅ | 4 | 27.9 |
| [case-225](run/case-225/) | efc3f7c2 | multi-session | ✅ | ◐ conditional | 5 | 35.8 |
| [case-226](run/case-226/) | 21d02d0d | multi-session | ✅ | ✅ | 4 | 23.2 |
| [case-227](run/case-227/) | 2311e44b_abs | multi-session | ✅ | ✅ | 6 | 44.8 |
| [case-228](run/case-228/) | 6456829e_abs | multi-session | ✅ | ✅ | 9 | 40.9 |
| [case-229](run/case-229/) | e5ba910e_abs | multi-session | ✅ | ✅ | 10 | 44.9 |
| [case-231](run/case-231/) | ba358f49_abs | multi-session | ✅ | ✅ | 7 | 46.0 |
| [case-233](run/case-233/) | gpt4_59149c77 | temporal-reasoning | ✅ | ✅ | 3 | 27.8 |
| [case-234](run/case-234/) | gpt4_f49edff3 | temporal-reasoning | ✅ | ✅ | 5 | 34.9 |
| [case-235](run/case-235/) | 71017276 | temporal-reasoning | ✅ | ✅ | 3 | 27.7 |
| [case-236](run/case-236/) | b46e15ed | temporal-reasoning | ✅ | ✅ | 4 | 28.3 |
| [case-237](run/case-237/) | gpt4_fa19884c | temporal-reasoning | ✅ | ◐ conditional | 4 | 34.4 |
| [case-238](run/case-238/) | 0bc8ad92 | temporal-reasoning | ✅ | ◐ conditional | 5 | 38.9 |
| [case-239](run/case-239/) | af082822 | temporal-reasoning | ✅ | ✅ | 2 | 21.9 |
| [case-240](run/case-240/) | gpt4_4929293a | temporal-reasoning | ✅ | ✅ | 3 | 23.4 |
| [case-241](run/case-241/) | gpt4_b5700ca9 | temporal-reasoning | ✅ | ✅ | 2 | 21.5 |
| [case-243](run/case-243/) | gpt4_1d4ab0c9 | temporal-reasoning | ✅ | ✅ | 3 | 23.9 |
| [case-244](run/case-244/) | gpt4_e072b769 | temporal-reasoning | ✅ | ✅ | 2 | 23.9 |
| [case-245](run/case-245/) | 0db4c65d | temporal-reasoning | ✅ | ✅ | 6 | 37.1 |
| [case-246](run/case-246/) | gpt4_1d80365e | temporal-reasoning | ✅ | ✅ | 4 | 36.6 |
| [case-247](run/case-247/) | gpt4_7f6b06db | temporal-reasoning | ✅ | ➖ underspecified | 7 | 42.1 |
| [case-248](run/case-248/) | gpt4_6dc9b45b | temporal-reasoning | ✅ | ✅ | 2 | 22.9 |
| [case-249](run/case-249/) | gpt4_8279ba02 | temporal-reasoning | ✅ | ✅ | 2 | 18.4 |
| [case-250](run/case-250/) | gpt4_18c2b244 | temporal-reasoning | ✅ | ✅ | 6 | 32.2 |
| [case-251](run/case-251/) | gpt4_a1b77f9c | temporal-reasoning | ✅ | ✅ | 10 | 71.7 |
| [case-252](run/case-252/) | gpt4_1916e0ea | temporal-reasoning | ✅ | ◐ conditional | 4 | 33.6 |
| [case-253](run/case-253/) | gpt4_7a0daae1 | temporal-reasoning | ✅ | ✅ | 3 | 21.7 |
| [case-254](run/case-254/) | gpt4_468eb063 | temporal-reasoning | ✅ | ✅ | 4 | 29.8 |
| [case-256](run/case-256/) | gpt4_1e4a8aeb | temporal-reasoning | ✅ | ✅ | 3 | 25.6 |
| [case-257](run/case-257/) | gpt4_4fc4f797 | temporal-reasoning | ✅ | ◐ conditional | 9 | 55.1 |
| [case-258](run/case-258/) | 4dfccbf7 | temporal-reasoning | ✅ | ✅ | 5 | 28.2 |
| [case-259](run/case-259/) | gpt4_61e13b3c | temporal-reasoning | ✅ | ✅ | 5 | 36.1 |
| [case-260](run/case-260/) | gpt4_45189cb4 | temporal-reasoning | ✅ | ➖ underspecified | 7 | 39.0 |
| [case-261](run/case-261/) | 2ebe6c90 | temporal-reasoning | ✅ | ✅ | 3 | 23.5 |
| [case-262](run/case-262/) | gpt4_e061b84f | temporal-reasoning | ✅ | ✅ | 5 | 39.8 |
| [case-264](run/case-264/) | gpt4_d6585ce8 | temporal-reasoning | ✅ | ✅ | 15 | 59.9 |
| [case-265](run/case-265/) | gpt4_4ef30696 | temporal-reasoning | ✅ | ✅ | 4 | 32.7 |
| [case-266](run/case-266/) | gpt4_ec93e27f | temporal-reasoning | ✅ | ✅ | 7 | 39.6 |
| [case-268](run/case-268/) | 8077ef71 | temporal-reasoning | ✅ | ✅ | 2 | 23.1 |
| [case-269](run/case-269/) | gpt4_f420262c | temporal-reasoning | ✅ | ◐ conditional | 12 | 58.7 |
| [case-270](run/case-270/) | gpt4_8e165409 | temporal-reasoning | ✅ | ✅ | 3 | 26.0 |
| [case-271](run/case-271/) | gpt4_74aed68e | temporal-reasoning | ✅ | ✅ | 4 | 23.3 |
| [case-272](run/case-272/) | bcbe585f | temporal-reasoning | ✅ | ✅ | 2 | 22.6 |
| [case-273](run/case-273/) | gpt4_21adecb5 | temporal-reasoning | ✅ | ✅ | 3 | 27.9 |
| [case-274](run/case-274/) | 5e1b23de | temporal-reasoning | ✅ | ✅ | 2 | 20.4 |
| [case-275](run/case-275/) | gpt4_98f46fc6 | temporal-reasoning | ✅ | ◐ conditional | 4 | 30.1 |
| [case-276](run/case-276/) | gpt4_af6db32f | temporal-reasoning | ✅ | ✅ | 2 | 24.3 |
| [case-277](run/case-277/) | eac54adc | temporal-reasoning | ✅ | ◐ conditional | 3 | 25.7 |
| [case-278](run/case-278/) | gpt4_7ddcf75f | temporal-reasoning | ✅ | ✅ | 2 | 22.1 |
| [case-279](run/case-279/) | gpt4_a2d1d1f6 | temporal-reasoning | ✅ | ✅ | 2 | 21.3 |
| [case-280](run/case-280/) | gpt4_85da3956 | temporal-reasoning | ✅ | ◐ conditional | 4 | 44.5 |
| [case-281](run/case-281/) | gpt4_b0863698 | temporal-reasoning | ✅ | ✅ | 2 | 18.3 |
| [case-282](run/case-282/) | gpt4_68e94287 | temporal-reasoning | ✅ | ✅ | 4 | 29.9 |
| [case-283](run/case-283/) | gpt4_e414231e | temporal-reasoning | ✅ | ✅ | 4 | 36.2 |
| [case-284](run/case-284/) | gpt4_7ca326fa | temporal-reasoning | ✅ | ✅ | 4 | 23.8 |
| [case-285](run/case-285/) | gpt4_7bc6cf22 | temporal-reasoning | ✅ | ✅ | 2 | 21.4 |
| [case-286](run/case-286/) | 2ebe6c92 | temporal-reasoning | ✅ | ✅ | 2 | 21.7 |
| [case-287](run/case-287/) | gpt4_e061b84g | temporal-reasoning | ✅ | ✅ | 4 | 33.8 |
| [case-288](run/case-288/) | 71017277 | temporal-reasoning | ✅ | ➖ underspecified | 6 | 45.0 |
| [case-289](run/case-289/) | b46e15ee | temporal-reasoning | ✅ | ✅ | 2 | 21.6 |
| [case-290](run/case-290/) | gpt4_d6585ce9 | temporal-reasoning | ✅ | ◐ conditional | 8 | 53.6 |
| [case-291](run/case-291/) | gpt4_1e4a8aec | temporal-reasoning | ✅ | ✅ | 2 | 23.6 |
| [case-292](run/case-292/) | gpt4_f420262d | temporal-reasoning | ✅ | ◐ conditional | 5 | 37.4 |
| [case-295](run/case-295/) | gpt4_4929293b | temporal-reasoning | ✅ | ✅ | 3 | 24.9 |
| [case-296](run/case-296/) | gpt4_468eb064 | temporal-reasoning | ✅ | ✅ | 2 | 22.5 |
| [case-297](run/case-297/) | gpt4_fa19884d | temporal-reasoning | ✅ | ✅ | 7 | 49.5 |
| [case-298](run/case-298/) | 9a707b82 | temporal-reasoning | ✅ | ✅ | 5 | 31.0 |
| [case-299](run/case-299/) | eac54add | temporal-reasoning | ✅ | ✅ | 4 | 31.1 |
| [case-300](run/case-300/) | 4dfccbf8 | temporal-reasoning | ✅ | ✅ | 2 | 21.7 |
| [case-302](run/case-302/) | 6e984302 | temporal-reasoning | ✅ | ✅ | 4 | 32.8 |
| [case-303](run/case-303/) | gpt4_8279ba03 | temporal-reasoning | ✅ | ✅ | 5 | 37.9 |
| [case-304](run/case-304/) | gpt4_b5700ca0 | temporal-reasoning | ✅ | ✅ | 3 | 30.4 |
| [case-305](run/case-305/) | gpt4_68e94288 | temporal-reasoning | ✅ | ✅ | 3 | 23.0 |
| [case-306](run/case-306/) | gpt4_2655b836 | temporal-reasoning | ✅ | ✅ | 5 | 39.0 |
| [case-307](run/case-307/) | gpt4_2487a7cb | temporal-reasoning | ✅ | ✅ | 4 | 23.5 |
| [case-308](run/case-308/) | gpt4_76048e76 | temporal-reasoning | ✅ | ✅ | 3 | 25.6 |
| [case-309](run/case-309/) | gpt4_2312f94c | temporal-reasoning | ✅ | ✅ | 3 | 27.6 |
| [case-310](run/case-310/) | 0bb5a684 | temporal-reasoning | ✅ | ✅ | 4 | 39.0 |
| [case-311](run/case-311/) | 08f4fc43 | temporal-reasoning | ✅ | ✅ | 3 | 28.6 |
| [case-312](run/case-312/) | 2c63a862 | temporal-reasoning | ✅ | ✅ | 3 | 32.9 |
| [case-313](run/case-313/) | gpt4_385a5000 | temporal-reasoning | ✅ | ✅ | 3 | 29.1 |
| [case-314](run/case-314/) | 2a1811e2 | temporal-reasoning | ✅ | ✅ | 4 | 33.2 |
| [case-315](run/case-315/) | bbf86515 | temporal-reasoning | ✅ | ✅ | 4 | 32.8 |
| [case-316](run/case-316/) | gpt4_5dcc0aab | temporal-reasoning | ✅ | ✅ | 2 | 22.4 |
| [case-317](run/case-317/) | gpt4_0b2f1d21 | temporal-reasoning | ✅ | ✅ | 4 | 31.2 |
| [case-318](run/case-318/) | f0853d11 | temporal-reasoning | ✅ | ◐ conditional | 4 | 27.2 |
| [case-319](run/case-319/) | gpt4_6ed717ea | temporal-reasoning | ✅ | ✅ | 4 | 30.6 |
| [case-320](run/case-320/) | gpt4_70e84552 | temporal-reasoning | ✅ | ✅ | 3 | 27.4 |
| [case-321](run/case-321/) | a3838d2b | temporal-reasoning | ✅ | ◐ conditional | 12 | 54.6 |
| [case-322](run/case-322/) | gpt4_93159ced | temporal-reasoning | ✅ | ✅ | 6 | 47.2 |
| [case-323](run/case-323/) | gpt4_2d58bcd6 | temporal-reasoning | ✅ | ✅ | 2 | 21.7 |
| [case-324](run/case-324/) | gpt4_65aabe59 | temporal-reasoning | ✅ | ✅ | 5 | 27.2 |
| [case-325](run/case-325/) | 982b5123 | temporal-reasoning | ✅ | ✅ | 4 | 35.2 |
| [case-326](run/case-326/) | b9cfe692 | temporal-reasoning | ✅ | ✅ | 4 | 31.4 |
| [case-327](run/case-327/) | gpt4_4edbafa2 | temporal-reasoning | ✅ | ✅ | 3 | 27.3 |
| [case-328](run/case-328/) | c8090214 | temporal-reasoning | ✅ | ✅ | 4 | 29.9 |
| [case-329](run/case-329/) | gpt4_483dd43c | temporal-reasoning | ✅ | ➖ underspecified | 5 | 36.8 |
| [case-330](run/case-330/) | e4e14d04 | temporal-reasoning | ✅ | ✅ | 3 | 25.1 |
| [case-331](run/case-331/) | c9f37c46 | temporal-reasoning | ✅ | ✅ | 4 | 31.2 |
| [case-332](run/case-332/) | gpt4_2c50253f | temporal-reasoning | ✅ | ✅ | 4 | 29.8 |
| [case-333](run/case-333/) | dcfa8644 | temporal-reasoning | ✅ | ✅ | 3 | 25.0 |
| [case-334](run/case-334/) | gpt4_b4a80587 | temporal-reasoning | ✅ | ✅ | 3 | 32.3 |
| [case-335](run/case-335/) | gpt4_9a159967 | temporal-reasoning | ✅ | ◐ conditional | 11 | 45.8 |
| [case-336](run/case-336/) | cc6d1ec1 | temporal-reasoning | ✅ | ✅ | 3 | 26.7 |
| [case-337](run/case-337/) | gpt4_8c8961ae | temporal-reasoning | ✅ | ✅ | 3 | 28.9 |
| [case-338](run/case-338/) | gpt4_d9af6064 | temporal-reasoning | ✅ | ➖ underspecified | 4 | 22.5 |
| [case-339](run/case-339/) | gpt4_7de946e7 | temporal-reasoning | ✅ | ✅ | 4 | 25.9 |
| [case-340](run/case-340/) | d01c6aa8 | temporal-reasoning | ✅ | ✅ | 5 | 40.0 |
| [case-341](run/case-341/) | 993da5e2 | temporal-reasoning | ✅ | ✅ | 3 | 28.3 |
| [case-342](run/case-342/) | a3045048 | temporal-reasoning | ✅ | ✅ | 3 | 25.4 |
| [case-343](run/case-343/) | gpt4_d31cdae3 | temporal-reasoning | ✅ | ✅ | 3 | 25.2 |
| [case-344](run/case-344/) | gpt4_cd90e484 | temporal-reasoning | ✅ | ◐ conditional | 3 | 25.8 |
| [case-345](run/case-345/) | gpt4_88806d6e | temporal-reasoning | ✅ | ✅ | 4 | 28.6 |
| [case-346](run/case-346/) | gpt4_4cd9eba1 | temporal-reasoning | ✅ | ◐ conditional | 3 | 21.9 |
| [case-347](run/case-347/) | gpt4_93f6379c | temporal-reasoning | ✅ | ✅ | 3 | 25.0 |
| [case-348](run/case-348/) | b29f3365 | temporal-reasoning | ✅ | ✅ | 4 | 25.8 |
| [case-349](run/case-349/) | gpt4_2f56ae70 | temporal-reasoning | ✅ | ✅ | 9 | 56.7 |
| [case-350](run/case-350/) | 6613b389 | temporal-reasoning | ✅ | ✅ | 3 | 20.1 |
| [case-351](run/case-351/) | gpt4_78cf46a3 | temporal-reasoning | ✅ | ✅ | 4 | 28.9 |
| [case-352](run/case-352/) | gpt4_0a05b494 | temporal-reasoning | ✅ | ◐ conditional | 7 | 51.1 |
| [case-353](run/case-353/) | gpt4_1a1dc16d | temporal-reasoning | ✅ | ✅ | 4 | 30.2 |
| [case-354](run/case-354/) | gpt4_2f584639 | temporal-reasoning | ✅ | ✅ | 4 | 31.3 |
| [case-355](run/case-355/) | gpt4_213fd887 | temporal-reasoning | ✅ | ✅ | 4 | 32.1 |
| [case-356](run/case-356/) | gpt4_5438fa52 | temporal-reasoning | ✅ | ✅ | 4 | 31.4 |
| [case-357](run/case-357/) | gpt4_c27434e8 | temporal-reasoning | ✅ | ✅ | 3 | 24.2 |
| [case-358](run/case-358/) | gpt4_fe651585 | temporal-reasoning | ✅ | ◐ conditional | 6 | 36.7 |
| [case-359](run/case-359/) | 8c18457d | temporal-reasoning | ✅ | ◐ conditional | 3 | 24.2 |
| [case-360](run/case-360/) | gpt4_70e84552_abs | temporal-reasoning | ✅ | ✅ | 8 | 55.5 |
| [case-361](run/case-361/) | gpt4_93159ced_abs | temporal-reasoning | ✅ | ✅ | 7 | 43.1 |
| [case-362](run/case-362/) | 982b5123_abs | temporal-reasoning | ✅ | ✅ | 4 | 35.7 |
| [case-363](run/case-363/) | c8090214_abs | temporal-reasoning | ✅ | ✅ | 8 | 51.6 |
| [case-364](run/case-364/) | gpt4_c27434e8_abs | temporal-reasoning | ✅ | ✅ | 9 | 41.5 |
| [case-365](run/case-365/) | gpt4_fe651585_abs | temporal-reasoning | ✅ | ✅ | 16 | 70.5 |
| [case-366](run/case-366/) | 6a1eabeb | knowledge-update | ✅ | ✅ | 5 | 33.7 |
| [case-367](run/case-367/) | 6aeb4375 | knowledge-update | ✅ | ✅ | 3 | 22.5 |
| [case-368](run/case-368/) | 830ce83f | knowledge-update | ✅ | ✅ | 3 | 23.3 |
| [case-369](run/case-369/) | 852ce960 | knowledge-update | ✅ | ✅ | 4 | 31.8 |
| [case-370](run/case-370/) | 945e3d21 | knowledge-update | ✅ | ✅ | 6 | 41.9 |
| [case-371](run/case-371/) | d7c942c3 | knowledge-update | ✅ | ✅ | 4 | 26.3 |
| [case-372](run/case-372/) | 71315a70 | knowledge-update | ✅ | ✅ | 3 | 24.9 |
| [case-373](run/case-373/) | 89941a93 | knowledge-update | ✅ | ✅ | 3 | 26.1 |
| [case-374](run/case-374/) | ce6d2d27 | knowledge-update | ✅ | ✅ | 4 | 30.9 |
| [case-375](run/case-375/) | 9ea5eabc | knowledge-update | ✅ | ➖ underspecified | 4 | 32.8 |
| [case-376](run/case-376/) | 07741c44 | knowledge-update | ✅ | ✅ | 2 | 22.5 |
| [case-377](run/case-377/) | a1eacc2a | knowledge-update | ✅ | ✅ | 4 | 25.4 |
| [case-378](run/case-378/) | 184da446 | knowledge-update | ✅ | ✅ | 3 | 28.9 |
| [case-379](run/case-379/) | 031748ae | knowledge-update | ✅ | ✅ | 4 | 24.7 |
| [case-380](run/case-380/) | 4d6b87c8 | knowledge-update | ✅ | ✅ | 3 | 25.8 |
| [case-381](run/case-381/) | 0f05491a | knowledge-update | ✅ | ✅ | 4 | 26.0 |
| [case-382](run/case-382/) | 08e075c7 | knowledge-update | ✅ | ✅ | 2 | 22.3 |
| [case-383](run/case-383/) | f9e8c073 | knowledge-update | ✅ | ✅ | 4 | 30.9 |
| [case-384](run/case-384/) | 41698283 | knowledge-update | ✅ | ✅ | 3 | 25.5 |
| [case-385](run/case-385/) | 2698e78f | knowledge-update | ✅ | ✅ | 4 | 29.1 |
| [case-386](run/case-386/) | b6019101 | knowledge-update | ✅ | ◐ conditional | 3 | 24.5 |
| [case-387](run/case-387/) | 45dc21b6 | knowledge-update | ✅ | ✅ | 3 | 18.5 |
| [case-388](run/case-388/) | 5a4f22c0 | knowledge-update | ✅ | ✅ | 2 | 20.4 |
| [case-389](run/case-389/) | 6071bd76 | knowledge-update | ✅ | ✅ | 3 | 23.8 |
| [case-390](run/case-390/) | e493bb7c | knowledge-update | ✅ | ✅ | 3 | 21.7 |
| [case-391](run/case-391/) | 618f13b2 | knowledge-update | ✅ | ➖ underspecified | 5 | 44.0 |
| [case-392](run/case-392/) | 72e3ee87 | knowledge-update | ✅ | ✅ | 3 | 26.7 |
| [case-393](run/case-393/) | c4ea545c | knowledge-update | ✅ | ✅ | 4 | 24.4 |
| [case-394](run/case-394/) | 01493427 | knowledge-update | ✅ | ✅ | 3 | 27.2 |
| [case-395](run/case-395/) | 6a27ffc2 | knowledge-update | ✅ | ✅ | 3 | 24.4 |
| [case-396](run/case-396/) | 2133c1b5 | knowledge-update | ✅ | ➖ underspecified | 4 | 35.5 |
| [case-397](run/case-397/) | 18bc8abd | knowledge-update | ✅ | ✅ | 3 | 25.1 |
| [case-398](run/case-398/) | db467c8c | knowledge-update | ✅ | ✅ | 2 | 21.2 |
| [case-399](run/case-399/) | 7a87bd0c | knowledge-update | ✅ | ✅ | 3 | 27.2 |
| [case-400](run/case-400/) | e61a7584 | knowledge-update | ✅ | ✅ | 2 | 20.2 |
| [case-401](run/case-401/) | 1cea1afa | knowledge-update | ✅ | ✅ | 4 | 31.7 |
| [case-402](run/case-402/) | ed4ddc30 | knowledge-update | ✅ | ✅ | 3 | 26.4 |
| [case-403](run/case-403/) | 8fb83627 | knowledge-update | ✅ | ✅ | 5 | 32.9 |
| [case-404](run/case-404/) | b01defab | knowledge-update | ✅ | ✅ | 2 | 20.7 |
| [case-405](run/case-405/) | 22d2cb42 | knowledge-update | ✅ | ✅ | 4 | 32.7 |
| [case-406](run/case-406/) | 0e4e4c46 | knowledge-update | ✅ | ✅ | 3 | 28.1 |
| [case-407](run/case-407/) | 4b24c848 | knowledge-update | ✅ | ✅ | 3 | 23.4 |
| [case-408](run/case-408/) | 7e974930 | knowledge-update | ✅ | ✅ | 3 | 29.1 |
| [case-409](run/case-409/) | 603deb26 | knowledge-update | ✅ | ✅ | 3 | 30.9 |
| [case-410](run/case-410/) | 59524333 | knowledge-update | ✅ | ✅ | 4 | 40.1 |
| [case-411](run/case-411/) | 5831f84d | knowledge-update | ✅ | ✅ | 3 | 25.6 |
| [case-412](run/case-412/) | eace081b | knowledge-update | ✅ | ✅ | 3 | 29.6 |
| [case-413](run/case-413/) | affe2881 | knowledge-update | ✅ | ✅ | 4 | 29.8 |
| [case-414](run/case-414/) | 50635ada | knowledge-update | ✅ | ◐ conditional | 4 | 24.9 |
| [case-415](run/case-415/) | e66b632c | knowledge-update | ✅ | ✅ | 4 | 34.0 |
| [case-416](run/case-416/) | 0ddfec37 | knowledge-update | ✅ | ✅ | 2 | 20.5 |
| [case-417](run/case-417/) | f685340e | knowledge-update | ✅ | ✅ | 4 | 31.6 |
| [case-418](run/case-418/) | cc5ded98 | knowledge-update | ✅ | ✅ | 3 | 23.6 |
| [case-419](run/case-419/) | dfde3500 | knowledge-update | ✅ | ✅ | 3 | 28.0 |
| [case-420](run/case-420/) | 69fee5aa | knowledge-update | ✅ | ✅ | 5 | 29.4 |
| [case-421](run/case-421/) | 7401057b | knowledge-update | ✅ | ✅ | 4 | 31.5 |
| [case-422](run/case-422/) | cf22b7bf | knowledge-update | ✅ | ✅ | 2 | 21.8 |
| [case-423](run/case-423/) | a2f3aa27 | knowledge-update | ✅ | ➖ underspecified | 5 | 42.2 |
| [case-424](run/case-424/) | c7dc5443 | knowledge-update | ✅ | ✅ | 5 | 37.6 |
| [case-425](run/case-425/) | 06db6396 | knowledge-update | ✅ | ✅ | 3 | 27.2 |
| [case-426](run/case-426/) | 3ba21379 | knowledge-update | ✅ | ✅ | 4 | 22.0 |
| [case-427](run/case-427/) | 9bbe84a2 | knowledge-update | ✅ | ✅ | 3 | 23.8 |
| [case-428](run/case-428/) | 10e09553 | knowledge-update | ✅ | ✅ | 3 | 25.8 |
| [case-429](run/case-429/) | dad224aa | knowledge-update | ✅ | ✅ | 6 | 39.7 |
| [case-430](run/case-430/) | ba61f0b9 | knowledge-update | ✅ | ✅ | 4 | 30.2 |
| [case-431](run/case-431/) | 42ec0761 | knowledge-update | ✅ | ✅ | 3 | 25.9 |
| [case-432](run/case-432/) | 5c40ec5b | knowledge-update | ✅ | ✅ | 3 | 28.4 |
| [case-433](run/case-433/) | c6853660 | knowledge-update | ✅ | ✅ | 3 | 26.6 |
| [case-434](run/case-434/) | 26bdc477 | knowledge-update | ✅ | ✅ | 3 | 26.3 |
| [case-435](run/case-435/) | 0977f2af | knowledge-update | ✅ | ➖ underspecified | 11 | 74.9 |
| [case-436](run/case-436/) | 6aeb4375_abs | knowledge-update | ✅ | ✅ | 6 | 46.8 |
| [case-438](run/case-438/) | 2698e78f_abs | knowledge-update | ✅ | ✅ | 9 | 39.7 |
| [case-439](run/case-439/) | 2133c1b5_abs | knowledge-update | ✅ | ✅ | 6 | 45.3 |
| [case-440](run/case-440/) | 0ddfec37_abs | knowledge-update | ✅ | ✅ | 5 | 26.4 |
| [case-441](run/case-441/) | f685340e_abs | knowledge-update | ✅ | ✅ | 6 | 42.7 |
| [case-442](run/case-442/) | 89941a94 | knowledge-update | ✅ | ➖ underspecified | 6 | 39.9 |
| [case-443](run/case-443/) | 07741c45 | knowledge-update | ✅ | ➖ underspecified | 7 | 35.9 |
| [case-444](run/case-444/) | 7161e7e2 | single-session-assistant | ✅ | ✅ | 2 | 24.1 |
| [case-445](run/case-445/) | c4f10528 | single-session-assistant | ✅ | ✅ | 2 | 22.5 |
| [case-446](run/case-446/) | 89527b6b | single-session-assistant | ✅ | ✅ | 2 | 16.9 |
| [case-447](run/case-447/) | e9327a54 | single-session-assistant | ✅ | ✅ | 2 | 21.3 |
| [case-448](run/case-448/) | 4c36ccef | single-session-assistant | ✅ | ✅ | 2 | 21.0 |
| [case-449](run/case-449/) | 6ae235be | single-session-assistant | ✅ | ✅ | 2 | 23.4 |
| [case-450](run/case-450/) | 7e00a6cb | single-session-assistant | ✅ | ✅ | 2 | 23.8 |
| [case-451](run/case-451/) | 1903aded | single-session-assistant | ✅ | ✅ | 2 | 20.3 |
| [case-452](run/case-452/) | ceb54acb | single-session-assistant | ✅ | ✅ | 2 | 25.4 |
| [case-453](run/case-453/) | f523d9fe | single-session-assistant | ✅ | ✅ | 2 | 24.1 |
| [case-454](run/case-454/) | 0e5e2d1a | single-session-assistant | ✅ | ✅ | 2 | 21.5 |
| [case-455](run/case-455/) | fea54f57 | single-session-assistant | ✅ | ✅ | 2 | 20.7 |
| [case-456](run/case-456/) | cc539528 | single-session-assistant | ✅ | ✅ | 2 | 20.6 |
| [case-457](run/case-457/) | dc439ea3 | single-session-assistant | ✅ | ✅ | 2 | 21.7 |
| [case-458](run/case-458/) | 18dcd5a5 | single-session-assistant | ✅ | ✅ | 3 | 27.4 |
| [case-459](run/case-459/) | 488d3006 | single-session-assistant | ✅ | ✅ | 2 | 22.7 |
| [case-460](run/case-460/) | 58470ed2 | single-session-assistant | ✅ | ✅ | 2 | 21.5 |
| [case-461](run/case-461/) | 8cf51dda | single-session-assistant | ✅ | ✅ | 2 | 21.6 |
| [case-462](run/case-462/) | 1d4da289 | single-session-assistant | ✅ | ✅ | 2 | 24.3 |
| [case-463](run/case-463/) | 8464fc84 | single-session-assistant | ✅ | ✅ | 2 | 20.5 |
| [case-464](run/case-464/) | 8aef76bc | single-session-assistant | ✅ | ✅ | 2 | 17.7 |
| [case-465](run/case-465/) | 71a3fd6b | single-session-assistant | ✅ | ✅ | 2 | 21.0 |
| [case-466](run/case-466/) | 2bf43736 | single-session-assistant | ✅ | ✅ | 2 | 21.9 |
| [case-467](run/case-467/) | 70b3e69b | single-session-assistant | ✅ | ✅ | 2 | 21.0 |
| [case-468](run/case-468/) | 8752c811 | single-session-assistant | ✅ | ✅ | 2 | 22.8 |
| [case-469](run/case-469/) | 3249768e | single-session-assistant | ✅ | ✅ | 2 | 18.0 |
| [case-470](run/case-470/) | 1b9b7252 | single-session-assistant | ✅ | ✅ | 2 | 21.5 |
| [case-471](run/case-471/) | 1568498a | single-session-assistant | ✅ | ✅ | 2 | 22.2 |
| [case-472](run/case-472/) | 6222b6eb | single-session-assistant | ✅ | ✅ | 4 | 29.2 |
| [case-473](run/case-473/) | e8a79c70 | single-session-assistant | ✅ | ✅ | 2 | 19.6 |
| [case-474](run/case-474/) | d596882b | single-session-assistant | ✅ | ✅ | 2 | 22.5 |
| [case-475](run/case-475/) | e3fc4d6e | single-session-assistant | ✅ | ✅ | 2 | 21.1 |
| [case-476](run/case-476/) | 51b23612 | single-session-assistant | ✅ | ✅ | 2 | 22.7 |
| [case-477](run/case-477/) | 3e321797 | single-session-assistant | ✅ | ✅ | 2 | 22.0 |
| [case-478](run/case-478/) | e982271f | single-session-assistant | ✅ | ✅ | 2 | 21.9 |
| [case-479](run/case-479/) | 352ab8bd | single-session-assistant | ✅ | ✅ | 2 | 20.5 |
| [case-480](run/case-480/) | fca762bc | single-session-assistant | ✅ | ✅ | 2 | 23.2 |
| [case-481](run/case-481/) | 7a8d0b71 | single-session-assistant | ✅ | ✅ | 3 | 26.3 |
| [case-482](run/case-482/) | a40e080f | single-session-assistant | ✅ | ✅ | 2 | 22.1 |
| [case-483](run/case-483/) | 8b9d4367 | single-session-assistant | ✅ | ✅ | 2 | 21.7 |
| [case-484](run/case-484/) | 5809eb10 | single-session-assistant | ✅ | ✅ | 2 | 21.3 |
| [case-485](run/case-485/) | 41275add | single-session-assistant | ✅ | ✅ | 2 | 23.3 |
| [case-486](run/case-486/) | 4388e9dd | single-session-assistant | ✅ | ✅ | 2 | 21.9 |
| [case-487](run/case-487/) | 4baee567 | single-session-assistant | ✅ | ✅ | 2 | 22.4 |
| [case-488](run/case-488/) | 561fabcd | single-session-assistant | ✅ | ✅ | 3 | 25.8 |
| [case-489](run/case-489/) | b759caee | single-session-assistant | ✅ | ✅ | 2 | 23.5 |
| [case-490](run/case-490/) | ac031881 | single-session-assistant | ✅ | ✅ | 3 | 23.9 |
| [case-491](run/case-491/) | 28bcfaac | single-session-assistant | ✅ | ✅ | 2 | 20.7 |
| [case-492](run/case-492/) | 16c90bf4 | single-session-assistant | ✅ | ✅ | 2 | 24.4 |
| [case-493](run/case-493/) | c8f1aeed | single-session-assistant | ✅ | ✅ | 2 | 21.1 |
| [case-494](run/case-494/) | eaca4986 | single-session-assistant | ✅ | ✅ | 4 | 32.5 |
| [case-495](run/case-495/) | c7cf7dfd | single-session-assistant | ✅ | ✅ | 2 | 18.2 |
| [case-496](run/case-496/) | e48988bc | single-session-assistant | ✅ | ✅ | 2 | 22.8 |
| [case-497](run/case-497/) | 1de5cff2 | single-session-assistant | ✅ | ✅ | 2 | 20.1 |
| [case-498](run/case-498/) | 65240037 | single-session-assistant | ✅ | ✅ | 2 | 23.3 |
| [case-499](run/case-499/) | 778164c6 | single-session-assistant | ✅ | ◐ conditional | 2 | 28.3 |
