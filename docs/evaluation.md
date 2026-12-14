# Evaluating robotic agents under a budget

**How often does the robot finish, how long does it take, and what did the agent need to know?** Report these together. An episode starts when the task and first observation are available and ends at termination, failure or the time limit. Specify any differences in the source protocol.

## Before comparing two results

| Record | What to check |
| --- | --- |
| Tasks | Benchmark version, suite, split, perturbations, held-out objects, number of tasks and trials per task. |
| Interface | Sensor views, proprioception, calibration, depth, environment state, reward, task IDs and success or progress signals visible to the agent. Distinguish evaluator-only signals. |
| Prior experience | Generic primitives, demonstrations, task-specific scripts, memory from earlier test attempts and whether the agent can update between episodes. |
| Execution | Planner and policy versions, tool library, robot, simulator or hardware, control rate, action representation, termination rule and allowed human interventions. |
| Budget | Limits on elapsed time, model calls, tokens, control steps and retries. Count failed and timed-out runs. |
| Timing | Measured wall time, simulator time, or a latency estimate. Name the hardware, API, network and warm-up policy when available. |

For a controlled ablation, fix the tasks, initial states, tools, executor and model unless the comparison explicitly changes one of them. If two protocols differ, show both and describe the difference. Keep simulation and hardware results in separate groups.

## What to report

| Quantity | Definition | Common pitfall |
| --- | --- | --- |
| Success rate | Successful episodes divided by all attempted episodes. Provide counts and distinguish task-macro from episode-weighted averages. | Dropping timeouts or failed attempts. |
| Success by a deadline | Episodes that succeeded by time T divided by all attempted episodes. Give T and its time unit. | Using only successful trials as the denominator. |
| Wall time | Median and P90 across all attempts, with the timeout stated. Give successful-trial times separately. | A fast failure can lower the average. |
| Calls and tokens | Count model requests by role, retries, tool invocations, and input and output tokens separately. Include helper models. | One planner decision can require multiple model calls. |
| Physical interaction | Count low-level control steps at a stated rate, primitive calls, interventions and contacts where available. | One skill call can hide a long trajectory. |
| Verification | Report failure detection recall and the fraction of failed steps incorrectly accepted, at a defined unit of analysis. | Reporting only the outcomes of detected failures. |
| Recovery | Recoveries divided by eligible failures under a stated retry budget. Record how a recovery is judged. | Local recovery and final task success can differ. |
| Cost per success | Total cost across all attempts divided by successful episodes. State the unit, prices and whether setup is included. Undefined with zero successes. | Ignoring the cost of unsuccessful runs. |
| Transfer and adaptation | Separate performance before adaptation, after a fixed experience budget and on unseen tasks with learning disabled. | Replaying a test solution can look like transfer. |

### Worked example

Imagine ten trials. Seven succeed, five of them within 30 seconds. The ten trials consume 140 planner requests. Success is **70%**, success by 30 seconds is **50%**, and the system spends **20 planner requests per success** across the workload. The mean is **14 requests per attempt**. All numbers in this example are illustrative.

### Timing parallel systems

Use the elapsed time between the episode boundaries. Record per-component spans for perception, planning, tools and motion. Summing overlapping spans double-counts work. For speculative systems, also count unused tool results and discarded generations. A shorter wait can come with more compute.

### Accounting for reuse

For a skill learned once and used in K episodes, report the acquisition cost, deployment cost and amortized cost per episode, all in the same units. Separate the development and evaluation tasks. If the number of future reuses is unknown, show several values of K.

## Evidence for the survey

Use one row per **paper × configuration × benchmark split × budget**. Cite the paper version and table or section. Use `NR` for unreported values, `NA` for inapplicable values and zero only for a measured zero. Keep published results distinct from local reproductions and illustrative examples.

## Further reading

- [Revisiting embodied evaluation of robot-use agents](https://openrua.ai/revisiting-rua) discusses budget matching and privileged information.
- [Agentic AI for Long-Horizon Robotic Tasks](https://arxiv.org/abs/2612.01746) discusses executor controls and the evaluation of success checks.
- [SpecRUA](https://arxiv.org/abs/2612.14929) separates inference savings from reductions in exposed waiting time.
