# Copy-paste prompt

**With Claude Code** (it does everything):

```
Install this skill and use it: https://github.com/muffoai/animated-video-skill
Make a full animated story video on this topic: [YOUR TOPIC]
Script, scenes, voices, animation and edit: all by the skill. 20 minutes. Give me the final MP4 and the thumbnail.
```

**With any other AI chat** (it writes the story, your computer makes the video): attach `references/story-guide.md`, `references/story-format.md` and `examples/everyone-forgot-you.txt`, then paste:

```
Write a story file on this topic: [YOUR TOPIC]
Follow both guides exactly. About 4,000 spoken words. Use original characters and an original plot. The example shows the format; do not reuse its story.
Write it in 5 parts. Output only the story text. Wait for "next" after each part.
```

Save the answer as `story.txt` in this folder and run `python make.py --story story.txt`.
