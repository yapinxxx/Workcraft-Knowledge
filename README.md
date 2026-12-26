# Workcraft Knowledge

Start with [WORK.md](WORK.md). Open one topic and follow its evidence when the decision affects your assignment. [Workcraft](https://github.com/yapinxxx/Workcraft) owns the implementation and its issue tracker. This library holds reviewed rationale and recovery instructions.

## Provenance

Imported two templates and the read-only health checker from [Knowledge-System kit 8a28275](https://github.com/yapinxxx/Knowledge-System/tree/8a28275712bdce04b97d3f8f0c9b9fe50615692f/kit). The imported files are templates/area.md, templates/decision.md and skills/knowledge-closeout/scripts/knowledge_check.py. The checker now skips private, local and generated folders on default scans and recognizes single-digit PR references. The index, roles and governance are project adaptations. Refresh the kit only after reviewing its changes.

## Resume without Leeway

Read [workcraft.env](workcraft.env) as plain data. Match the project URL and slug against the intended checkout. Read [device recovery](decisions/device-settings.md) before choosing local paths. Obtain the current assignment from the project Manager. If helpers are absent, use the source links in the topic index directly. Recreate optional help in a fresh directory with owner-approved paths. Never overwrite an existing workspace to recover a helper.

## Local checks

Enable the tracked guards with `git config --local core.hooksPath .githooks`. Run `python3 -I skills/knowledge-closeout/scripts/knowledge_check.py` and read the report. It reports findings without failing the command. Run `python3 -I tools/check_public.py --history` to check paths. See [governance](GOVERNANCE.md) for content review and limits.
