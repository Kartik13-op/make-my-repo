# Anti-slop writing rules

Write for a developer deciding whether to use, run, or contribute to the project. Prefer concrete behavior, exact paths, and tested commands over promotional language.

## Banned decoration

Do not add decorative emoji to headings, feature lists, steps, or callouts. This includes `🚀`, `✨`, `✅`, `🔥`, `💡`, `🎯`, `⚡`, and `🎉`. Do not use emoji as bullet markers or decorate each item in a list with a checkmark. Use ordinary Markdown headings and bullets.

## Banned filler

Do not use these stock terms as praise or filler: `delve`, `tapestry`, `unleash`, `supercharge`, `game-changer`, `cutting-edge`, `seamless`, `robust`, `elevate`, `revolutionize`, `empower`, and `comprehensive suite`. A literal mention in code or a discussion of the writing rules is allowed; generated project prose should use precise alternatives.

## Writing rules

- State what the software does, who uses it, and what it needs.
- Verify command names and options against manifests, source, CI, or help output.
- Tie every configuration claim to a real setting and describe its default when known.
- Replace broad praise with observable behavior, supported formats, or limitations.
- Keep headings descriptive and paragraphs short. Remove claims that do not help a reader use or maintain the project.

## Before and after

1. Before: `This cutting-edge tool will revolutionize your workflow.` -> After: `The command reads a TOML file and writes a normalized JSON file.`
2. Before: `Unleash a seamless experience with our robust platform.` -> After: `The server exposes a JSON API and stores records in SQLite.`
3. Before: `Delve into a comprehensive suite of powerful features.` -> After: `The package provides a parser, a validator, and a formatter.`
4. Before: `This game-changer supercharges every team.` -> After: `The cache avoids repeated requests for the same key.`
5. Before: `✨ Everything you need, all in one place! ✅` -> After: `Install the package, then run the command shown below.`

The checker skips Markdown inline-code spans so literal examples in this guide remain readable. Do not use that exception to hide promotional prose.
