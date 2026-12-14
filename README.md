# RoboAgent Optimization Survey

**How can a robot finish more tasks with the same amount of time, compute and physical interaction?**

This reading list follows a robotic agent from a single decision through a full episode to learning across attempts. It focuses on manipulation with language and vision-language planners, tools, programs and learned controllers. A few related systems illustrate mechanisms that may transfer to manipulation.

[中文分类说明](docs/taxonomy.zh-CN.md) · [Paper index](data/papers.csv) · [BibTeX](references.bib) · [Evaluation guide](docs/evaluation.md) · [Results template](data/results-template.csv)

## Where to start

| If the robot… | Compare | What to measure |
| --- | --- | --- |
| loses track of an object after occlusion | [Perception and context](#d1-perception-and-context) | Success on tasks that require earlier observations |
| spends too long on each response | [Reasoning and inference](#d2-reasoning-and-inference) | Decision latency and tokens per request |
| asks for guidance after every motion | [Decision frequency](#e1-decision-frequency) and [skill composition](#e2-action-and-skill-composition) | Calls per episode and missed interventions |
| pauses between otherwise correct actions | [Asynchronous execution](#e3-asynchronous-execution) | Time spent waiting and wasted speculative work |
| repeats a failed grasp | [Verification and recovery](#e4-verification-and-recovery) | Detection accuracy, recovery and additional actions |
| solves the same subproblem from scratch | [Reuse](#x1-memory-and-skill-reuse) and [self-improvement](#x2-self-improvement-and-learning) | Acquisition cost and transfer to unseen tasks |

## Scope and classification

Each paper has one primary category based on the decision or behavior it changes. Secondary labels in the [CSV](data/papers.csv) capture overlap. For example, [ChunkAct](https://arxiv.org/abs/2610.18874) changes the unit of execution (E2), which also changes planner frequency (E1) and how procedural memory is reused (X1).

We include VLA and world-action models when their role in an agent changes how it observes, decides, acts or learns. Architecture-only speedups without an agent-level connection fall outside this collection. The list is selective and in progress. Dates refer to initial arXiv submissions. Repository links identify project resources and do not imply that results have been reproduced.

<!-- BEGIN CATALOG -->

**32 methods · 5 benchmarks · 4 related surveys**

## Single decision

### D1 Perception and context

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-11 | [Embo-Harness](https://arxiv.org/abs/2611.31201) | Studies how observation format, spatial targets and short action sequences affect closed-loop control. | [PDF](https://arxiv.org/pdf/2611.31201) · [Repo](https://github.com/DravenALG/Embo-Harness) |
| 2026-10 | [SERA](https://arxiv.org/abs/2610.29560) | Maintains task state from observations and execution feedback when the current view cannot reveal past progress. | [PDF](https://arxiv.org/pdf/2610.29560) |
| 2026-03 | [Chameleon](https://arxiv.org/abs/2603.24576) | Uses geometry and goal-directed recall to distinguish scenes that look alike after different interaction histories. | [PDF](https://arxiv.org/pdf/2603.24576) |
| 2023-07 | [VoxPoser](https://arxiv.org/abs/2307.05973) | Builds 3D value maps from language and visual evidence to guide motion planning. | [PDF](https://arxiv.org/pdf/2307.05973) · [Repo](https://github.com/huangwl18/VoxPoser) |

### D2 Reasoning and inference

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [RUAcc-3D](https://arxiv.org/abs/2612.11103) | Pairs a simulated accelerator design with geometric tools. Separate projected hardware latency from measured tool effects. | [PDF](https://arxiv.org/pdf/2612.11103) |
| 2026-12 | [Fast-RUA](https://arxiv.org/abs/2612.06021) | Offloads geometry to perception tools and trains the model to produce concise reasoning before tool calls. | [PDF](https://arxiv.org/pdf/2612.06021) · [Repo](https://github.com/roboterax/Fast-RUA) |
| 2026-10 | [OpenRUA](https://arxiv.org/abs/2610.02459) | Tests how far a coding agent can get with shell access to ROS 2 and a minimal set of supporting tools. | [PDF](https://arxiv.org/pdf/2610.02459) · [Repo](https://github.com/terminalworld/OpenRUA) |
| 2022-04 | [SayCan](https://arxiv.org/abs/2204.01691) | Combines language-model scores with skill affordances to rank next steps by relevance and feasibility. | [PDF](https://arxiv.org/pdf/2204.01691) · [Project](https://say-can.github.io/) |

## One episode

### E1 Decision frequency

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [MIRA](https://arxiv.org/abs/2612.08595) | Lets the action policy signal execution progress so the planner can decide when to deliberate again. | [PDF](https://arxiv.org/pdf/2612.08595) |
| 2026-11 | [Boundary-Aware Policy Learning](https://arxiv.org/abs/2611.32238) | Expands the set of states from which a policy can take over, allowing the agent to hand off earlier. | [PDF](https://arxiv.org/pdf/2611.32238) |
| 2026-11 | [Reasoning on Call](https://arxiv.org/abs/2611.26341) | Monitors progress and predicted next subtasks to trigger review only when execution or the plan may need repair. | [PDF](https://arxiv.org/pdf/2611.26341) |
| 2026-03 | [RARRL](https://arxiv.org/abs/2603.16673) | Learns when to reason, which role to call and how much budget to spend. Includes evaluation using empirical latency profiles. | [PDF](https://arxiv.org/pdf/2603.16673) |

### E2 Action and skill composition

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-11 | [X-Harness](https://arxiv.org/abs/2611.34778) | Tests how policy code, tools and intervention timing interact with the capabilities of VLM planners and VLA or WAM executors. | [PDF](https://arxiv.org/pdf/2611.34778) · [Repo](https://github.com/google-research/x-as-policies) |
| 2026-10 | [ChunkAct](https://arxiv.org/abs/2610.18874) | Compiles procedural memory into chains of primitives that run from a single planner call and report failures. | [PDF](https://arxiv.org/pdf/2610.18874) · [Repo](https://github.com/bingxin-xu/ChunkAct) |
| 2026-07 | [Harness VLA](https://arxiv.org/abs/2607.08448) | Combines analytic motion primitives with a frozen VLA for contact-rich phases, using experience to guide retries. | [PDF](https://arxiv.org/pdf/2607.08448) · [Repo](https://github.com/RLinf/RPent) |
| 2025-02 | [Hi Robot](https://arxiv.org/abs/2502.19417) | Translates open-ended instructions and user corrections into short commands for a low-level policy. | [PDF](https://arxiv.org/pdf/2502.19417) |
| 2022-09 | [Code as Policies](https://arxiv.org/abs/2209.07753) | Generates programs that compose perception and control APIs into reusable robot behaviors. | [PDF](https://arxiv.org/pdf/2209.07753) · [Project](https://code-as-policies.github.io/) |

### E3 Asynchronous execution

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [SpecRUA](https://arxiv.org/abs/2612.14929) | Prefetches read-only tools during reasoning and prepares follow-up queries during motion. The target model commits actions. | [PDF](https://arxiv.org/pdf/2612.14929) · [Repo](https://github.com/LAMDA-effML/SpecRUA) |
| 2026-07 | [TypeGo](https://arxiv.org/abs/2607.05482) | Overlaps planning and motion while scheduling concurrent goals on a quadruped. Provides a systems comparison beyond manipulation. | [PDF](https://arxiv.org/pdf/2607.05482) |
| 2026-04 | [AgenticCache](https://arxiv.org/abs/2604.24039) | Reuses plan transitions while a background model validates the cache. Evaluated in multi-agent embodied simulation. | [PDF](https://arxiv.org/pdf/2604.24039) · [Repo](https://github.com/hojoonleokim/MLSys26_AgenticCache) |

### E4 Verification and recovery

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [FlashRUA](https://arxiv.org/abs/2612.13580) | Separates motion generation from a visual monitor that can interrupt the running primitive. | [PDF](https://arxiv.org/pdf/2612.13580) |
| 2026-11 | [DiMuRe](https://arxiv.org/abs/2611.04226) | Checks preconditions after a disturbance and chooses among program reuse, recovery skills and replanning. | [PDF](https://arxiv.org/pdf/2611.04226) |
| 2023-07 | [DoReMi](https://arxiv.org/abs/2307.00329) | Generates execution constraints and checks them visually to detect deviations from the plan. | [PDF](https://arxiv.org/pdf/2307.00329) · [Project](https://sites.google.com/view/doremi-paper) |
| 2022-07 | [Inner Monologue](https://arxiv.org/abs/2207.05608) | Feeds success checks, scene descriptions and human input back to the planner during execution. | [PDF](https://arxiv.org/pdf/2207.05608) |

## Across episodes

### X1 Memory and skill reuse

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [Kinex](https://arxiv.org/abs/2612.12448) | Contrasts compiling a standalone task program with retaining callable skills for later agent decisions. | [PDF](https://arxiv.org/pdf/2612.12448) |
| 2026-11 | [Demo2Skill](https://arxiv.org/abs/2611.39453) | Transfers demonstrations through simulation to obtain callable dexterous skills that can be adapted across object geometries. | [PDF](https://arxiv.org/pdf/2611.39453) |
| 2026-11 | [PyRUA-REAL](https://arxiv.org/abs/2611.06768) | Retains executable skills and records from physical trials to guide later exploration and code revision. | [PDF](https://arxiv.org/pdf/2611.06768) |
| 2026-09 | [RoboSkill](https://arxiv.org/abs/2609.37810) | Turns exploration and execution traces into reusable guidance and code for future attempts. | [PDF](https://arxiv.org/pdf/2609.37810) |

### X2 Self-improvement and learning

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [R²SI](https://arxiv.org/abs/2612.11024) | Revises shared instructions, tools and execution settings using development episodes while keeping model weights fixed. | [PDF](https://arxiv.org/pdf/2612.11024) |
| 2026-12 | [e²RUA](https://arxiv.org/abs/2612.10501) | Uses capability checks and execution traces to revise the agent interface while keeping the executor fixed. | [PDF](https://arxiv.org/pdf/2612.10501) · [Project](https://bbbbhua1.github.io/e2RUA-page/) |
| 2026-11 | [ReSkill](https://arxiv.org/abs/2611.10510) | Locates recurring failures in a task graph and tests proposed skill revisions before deployment without an online agent. | [PDF](https://arxiv.org/pdf/2611.10510) |
| 2026-10 | [RoboArchitect](https://arxiv.org/abs/2610.42141) | Uses rollout failures to revise code around a frozen policy and evaluates the resulting agent on held-out scenes and tasks. | [PDF](https://arxiv.org/pdf/2610.42141) · [Repo](https://github.com/roboarchitect-ai/RoboArchitect) |

## Benchmarks

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-10 | [RobotAgentBench](https://arxiv.org/abs/2610.34649) | Household autonomy ranging from individual manipulation tasks to open-ended assistance. | [PDF](https://arxiv.org/pdf/2610.34649) · [Repo](https://github.com/AetherLabsAI/RobotAgentBench) |
| 2026-07 | [RoboDojo](https://arxiv.org/abs/2607.04434) | Simulation and physical manipulation evaluations. Record which track was used. | [PDF](https://arxiv.org/pdf/2607.04434) · [Repo](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| 2025-10 | [LIBERO-PRO](https://arxiv.org/abs/2510.03827) | Perturbs objects, starting states, instructions and environments to test generalization. | [PDF](https://arxiv.org/pdf/2510.03827) · [Repo](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| 2025-06 | [RoboTwin 2.0](https://arxiv.org/abs/2506.18088) | Bimanual manipulation with domain randomization. Keep clean and randomized evaluation conditions separate. | [PDF](https://arxiv.org/pdf/2506.18088) · [Repo](https://github.com/RoboTwin-Platform/RoboTwin) |
| 2023-06 | [LIBERO](https://arxiv.org/abs/2306.03310) | Manipulation suites that probe transfer across tasks. Preserve suite names, task IDs and initial-state splits in reports. | [PDF](https://arxiv.org/pdf/2306.03310) · [Repo](https://github.com/Lifelong-Robot-Learning/LIBERO) |

## Related surveys

| Date | Paper | Focus | Links |
| --- | --- | --- | --- |
| 2026-12 | [Long-horizon agent design](https://arxiv.org/abs/2612.01746) | Compares planning, feedback, grounding, memory and agent topology across robot frameworks. | [PDF](https://arxiv.org/pdf/2612.01746) |
| 2026-11 | [Agentic Robotics](https://arxiv.org/abs/2611.39572) | Links state representation and action interfaces to planning, feedback and capability improvement. | [PDF](https://arxiv.org/pdf/2611.39572) |
| 2026-10 | [Towards Agentic Robots](https://arxiv.org/abs/2610.20442) | Organizes agentic robotics by model, data, environment and harness. | [PDF](https://arxiv.org/pdf/2610.20442) · [Repo](https://github.com/chonghanqin/Awesome-Agentic-Robots) |
| 2026-01 | [Toward Efficient Agents](https://arxiv.org/abs/2601.14192) | Places memory, tools and planning in the wider literature on agent efficiency. | [PDF](https://arxiv.org/pdf/2601.14192) |

<!-- END CATALOG -->

## Comparing results

Start with the [evaluation guide](docs/evaluation.md) and the [results template](data/results-template.csv). Compare success at a fixed budget, then compare cost at matched success. Keep track of what the agent could observe and which skills it saw before testing. [OpenRUA's evaluation discussion](https://openrua.ai/revisiting-rua) and the [uni-robot-agent framework](https://github.com/Open-RUA/uni-robot-agent) offer useful starting points.

## Open questions

- When can a long action sequence safely replace several short decisions? Measure how quickly the agent detects a deviation as the sequence gets longer.
- Does asynchronous execution still save time if the next observation invalidates speculative work?
- After how many new tasks does a reusable skill recover the time spent acquiring it? Separate transfer from replay of a known solution.

## Contributing

Suggest a paper through [an issue](https://github.com/continuity3/RoboAgent-Optimization-Survey/issues/new) with its link, main intervention and evaluation setting. For a pull request, edit [data/papers.csv](data/papers.csv) and run `python3 scripts/build.py` to refresh the catalog and bibliography. Use `python3 scripts/build.py --check` to verify consistency. The bibliography cites arXiv versions. Check the proceedings when a venue-specific citation is needed.
