# Resume the CAD retry in Terra Goal mode

**For the 143 post-B1 reviews, use the [new goal](TERRA_CAD_POST_B1.md#copy-into-a-new-terra-chat).** The original open queue below has finished.

Use one writer. If a continuous goal is already running, leave it running. To resume a paused run in the same chat, send this short message.

> Resume the continuous CAD retry. Reread kicad_agents/TERRA_CAD_RETRY.md now and after each context compaction. Use the live queue. After every save, fetch the next open ID. Five results is a progress checkpoint. Keep going until zero open or a run-wide blocker.

For a fresh goal, copy the command below. The [guide](TERRA_CAD_RETRY.md) explains the eight routes and provides tested examples.

```text
/goal Continue the CAD retry in C:\gh\oomp_electronic_version_5. Work through every open retry ID until each has a verified outcome or a specific documented blocker.

Read kicad_agents/TERRA_CAD_RETRY.md first, then CAD_RESEARCH.md, TERRA_CAD_CHECKPOINT.md, TERRA_CAD_REVIEW.md and component_records/CAD_RETRY_PILOTS.md in that directory. Follow ADDING_COMPONENTS.md for evidence and intake.

Use cad_research find and inspect before requesting another PDF. Try the in-app browser, then the browser_research_agent check-browser and stage-datasheet commands. Verify actual pages, URL and hash before import. No direct HTTP. For pin-one marks, oblong pads and mechanical anchors use the documented cad_custom --preview workflow before registering any master.

On start, resume and after each context compaction, reread the retry guide, check unfinished commands and run python -B -X utf8 -m kicad_agents.cad_review --retry and then python -B -X utf8 -m kicad_agents.cad_review --next 1. Past pause reports and trial instructions are historical. Respect new user instructions. Use a single writer. Follow each next_check by exact ID and resolve independent issues too. Preserve prior restrictions and verified subsets.

After each save immediately fetch the next open ID. Every five results, checkpoint and send a progress update, then keep working in the same turn. Keep log excerpts short. Finish when the unfiltered retry queue has zero open. Stop early only for a user request or a genuine run-wide blocker. Record the reason and any unfinished work. Leave uninvestigated IDs open.

For confirmed DIP ICs use the correct stock KiCad footprint for machine and hand, including stock holes, silk and courtyard. Keep assembly warnings. Verify pin functions, polarity, orientation and lead form. Use the guide's rules for variants, generic parts, conflicts, drawings, custom symbols, footprints and exposed pads. No guessing identities or enabling project fallback.

For changed IDs rebuild twice, check pin maps and actual geometry, inspect previews, refresh local file tables and run focused tests. Use kicad_agents.cad_retry first as a dry run, then --save. If evidence is missing, preserve safe assets, record the precise blocker and move on. Preserve unrelated edits. No whole-catalogue generation, shared packaging, separate project changes, commits or pushes.

Finish with python -B -X utf8 -m kicad_agents.cad_review --verify and --retry. Report outcomes by route, tests, unresolved IDs and the evidence or decision needed for each.
```
