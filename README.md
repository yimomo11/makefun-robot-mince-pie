# Makefun Robot Mince Pie

A tiny one-sentence entry for a make.fun writing contest.

## About the contest

The challenge asks for a single sentence spoken by a household robot
that has eaten the last mince pie at Christmas and now has to explain
itself. The robot's defence is that the cat was circling the pie, and
that unlike the robot, the cat has never apologised for anything or
updated her firmware.

## The entry

> I ate the last mince pie because the cat was circling it, and unlike me, she has never once apologised or updated her firmware.

## How to run

```bash
python3 main.py
```

No dependencies are needed beyond the Python 3 standard library.

## Output

Running the script does two things:

1. It prints the sentence to standard output.
2. It writes the same sentence, followed by a newline, to
   `/output/entry.txt`, creating the output directory first if it
   does not already exist.

The sentence itself is stored in the `TEXT` constant in `main.py`,
so the printed line and the file contents always match.

## License

MIT
