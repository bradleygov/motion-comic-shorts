# Scheduled task prompt template

Copy `projects/idiom-skits/scheduled-task.md` and replace:

| Placeholder | Idiom Skits value |
|---|---|
| Series name / description | Idiom Skits, 1,000 animated 25-45 s idiom skits |
| HOME folder | <DRIVE>\Idioms |
| Drive folder ID (bridge) | <DRIVE_FOLDER_ID> |
| Master list file | Idiom_Skits_Master_0001-1000.md |
| Studio artifact slug | <STUDIO_ARTIFACT_SLUG> |
| Voice ID | 4oKyx8FUaNzrMOtlPnMz (James) |
| Script rules (step 1) | hook, term, literal, real, scenario, deadpan punchline |
| Bridge file prefix | _idNNNN_ |
| Schedule | daily 05:17 SAST |

Then create the task with requires_local_device = true and the HOME folder, and turn on "Require this computer" in the Claude desktop app.
