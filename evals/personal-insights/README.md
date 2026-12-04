# Personal Insights eval

Compare two complete `skills/` trees with the same three synthetic vault tasks: a Term with tempting external commentary and two owner scenes (one implicit), an existing Concept with one owner scene and a legacy outside summary, and an Entity with only a passing mention. No real vault is read or written. The Concept fixture authorizes its own direct update because this eval tests the written section, not the separate-reviewer gate.

```bash
# From the candidate checkout; use the baseline revision you intend to compare.
git worktree add --detach /path/to/baseline origin/main
ws="$PWD/evals/results/personal-insights-workspace/iteration-1"
python3 evals/personal-insights/run.py --old-skills /path/to/baseline/skills "$ws"
python3 evals/personal-insights/grade.py "$ws"
# SKILL_CREATOR points to the Anthropic skill-creator directory.
python3 "$SKILL_CREATOR/eval-viewer/generate_review.py" "$ws" \
  --skill-name "Personal Insights" --static "$ws/review.html"
```

The runner launches isolated one-shot Hermes sessions on the `sol` and `opus` routes' model/provider pairs (medium effort). Every run gets a private vault and is graded only after the recorded model read its assigned skill, changed only the target page and read it back. The grader checks links, exact quotes, thematic headings, a closing takeaway or an explicit no-scene result, and separation of attributed outside views. Review the output for scene fidelity and takeaway usefulness; the mechanical assertions do not judge these exhaustively.

## Initial comparison

Baseline: `62ede4862e13527874ebe9438b2b16251da74c0f` (`origin/main`). One run per case/config/model; scores pool assertion counts, not case-average percentages.

| Executor | Config | Term | Concept | Entity | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | `old_skill` | 4/7 | 5/7 | 3/4 | 12/18 |
| GPT-6.2 Sol | `with_skill` | 7/7 | 7/7 | 4/4 | 18/18 |
| Claude Opus 5.5 | `old_skill` | 4/7 | 0/7 | 1/4 | 5/18 |
| Claude Opus 5.5 | `with_skill` | 7/7 | 7/7 | 4/4 | 18/18 |

The old Term skill found and quoted both scenes on both models, but omitted themes, a closing takeaway and the separate outside-perspective heading. For Concept, Sol retained the owner scene without a takeaway and Opus omitted Personal Insights; neither separated the legacy outside view under its own heading. The old Entity outputs narrated the passing mention; both new outputs state that no owner scene is documented. The original Concept attempt blocked both Sol writes on separate-reviewer availability; all four Concept cells were rerun under the same fixture-local authorization and replaced in the table.

Authoring references: [Anthropic skill-creator at `6e83444`](https://github.com/anthropics/skills/tree/6e83444ffacecd38b93d1be8381967de84a427f6/skills/skill-creator), [Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), and [GPT-6.2 Astra](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra#prompting-best-practices). The guides informed the concise rationale, positive instructions, bounded examples and template-led format. Fable and Astra were not the eval executors.
