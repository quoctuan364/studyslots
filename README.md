# StudySlots

StudySlots checks whether your schoolwork fits before its deadlines and shows where you need more time. It runs offline in Python 3.9+ with no dependencies or accounts.

```shell
python studyslots.py example.json
```

The seven availability values run Monday to Sunday. Tasks use 25-minute sessions and deadlines include the whole due day. The example deliberately overbooks Tuesday by one session. Change Tuesday's availability from 25 to 50 and run again to resolve the gap.

The planner assigns the earliest available sessions to the earliest deadlines. When tasks share a deadline, their order in the input breaks the tie. It tracks unmet sessions separately and continues to schedule later work. All example data is synthetic. StudySlots does not store, transmit, or request personal information.

Exit status 0 means all tasks fit, 1 means the plan contains a deadline gap, and 2 means the input could not be processed.

## Devpost project description

**Track:** Open  
**Tagline:** See which assignments fit before their deadlines, one study block at a time.

**Inspiration.** A weekly plan can look manageable in total while a Tuesday deadline still runs out of time. StudySlots helps students see the shortfall early enough to adjust their plans.

**What it does.** Enter a weekly availability budget, deadlines, and the estimated time for each assignment. StudySlots returns a dated schedule and highlights exactly how many minutes are missing for each deadline. It keeps planning later tasks even when an early one cannot fit.

**How it works.** A dependency-free Python program allocates fixed 25-minute sessions in earliest-deadline order. The demo runs the same workload twice. Adding one Tuesday session resolves the initial gap without moving the Friday assignment.

**Limitations.** The planner assumes every task can start immediately, work can be split into 25-minute blocks, and availability repeats weekly. It uses time estimates supplied by the user. It has not been evaluated with real students.

**AI and tool disclosure.** OpenAI Codex generated the concept, Python source, synthetic examples, project copy and demo production script. Python and its standard library run the planner. Pillow and FFmpeg were used to produce the captioned demo. The planner itself uses a deterministic algorithm and makes no model calls.

## Submission checklist

- Copy the project description into the Devpost project page.
- Add the source repository URL once the source is published.
- Add the demo URL after uploading the MP4 to YouTube or Vimeo with embedding enabled.
- Select Open and list all actual eligible team members.
- Confirm the entrant can accurately make all eligibility and authorship declarations before submitting.

