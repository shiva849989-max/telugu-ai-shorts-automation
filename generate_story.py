from datetime import datetime, timezone
from pathlib import Path

# Phase 1: a no-API starter that proves the scheduled GitHub Actions workflow.
# Later we can connect a free-tier AI API for original stories.

STORIES = [
    {
        "title": "చిన్న ఉడుత చేసిన గొప్ప సహాయం",
        "hook": "ఒక చిన్న ఉడుత చేసిన పని మొత్తం అడవిని మార్చేసింది!",
        "scenes": [
            "ఒక అడవిలో చిన్న ఉడుతకు ఒక్క పండు మాత్రమే దొరికింది.",
            "దారిలో ఆకలితో ఉన్న చిన్న పక్షి కనిపించింది.",
            "ఉడుత తన పండును రెండు భాగాలుగా చేసి పక్షికి ఇచ్చింది.",
            "ఆ సహాయం చూసిన ఇతర జంతువులు కూడా ఆహారం పంచుకున్నాయి.",
            "ఆ రోజు అడవిలో ఎవ్వరూ ఆకలితో ఉండలేదు."
        ],
        "moral": "పంచుకుంటే ఆనందం రెట్టింపు అవుతుంది."
    },
    {
        "title": "ధైర్యమైన చిన్న దీపం",
        "hook": "చీకటిని గెలవడానికి పెద్ద వెలుగు అవసరం లేదు!",
        "scenes": [
            "ఒక గ్రామంలో రాత్రి అకస్మాత్తుగా విద్యుత్ పోయింది.",
            "ఒక చిన్న దీపం తన వెలుగును కోల్పోకుండా వెలిగింది.",
            "ఆ వెలుగుతో ఒక చిన్నారి తన దారిని కనుగొన్నాడు.",
            "ఆ చిన్న దీపం చూసి అందరూ తమ దీపాలను వెలిగించారు.",
            "చిన్న వెలుగులు కలసి గ్రామమంతా ప్రకాశించాయి."
        ],
        "moral": "చిన్న ప్రయత్నం కూడా పెద్ద మార్పు తీసుకురాగలదు."
    },
    {
        "title": "నిజాయితీగల బాలుడు",
        "hook": "దొరికిన డబ్బు అతని జీవితాన్ని మార్చింది… కానీ అతను తీసుకున్న నిర్ణయం గొప్పది!",
        "scenes": [
            "పాఠశాలకు వెళ్తున్న బాలుడికి దారిలో ఒక పర్సు దొరికింది.",
            "పర్సులో డబ్బుతో పాటు ఒక చిరునామా కూడా ఉంది.",
            "బాలుడు ఆ చిరునామా వెతికి యజమానికి పర్సు ఇచ్చాడు.",
            "ఆ వ్యక్తి బాలుడి నిజాయితీకి కృతజ్ఞతలు తెలిపాడు.",
            "బాలుడు చిరునవ్వుతో తన పాఠశాలకు వెళ్లిపోయాడు."
        ],
        "moral": "నిజాయితీనే నిజమైన సంపద."
    }
]

today = datetime.now(timezone.utc).date()
story = STORIES[today.toordinal() % len(STORIES)]

out = Path("output")
out.mkdir(exist_ok=True)
content = [
    f"# {story['title']}",
    "",
    f"**Date (UTC):** {today.isoformat()}",
    "**Format:** YouTube Shorts | 9:16 | 30–45 seconds",
    "",
    "## Opening hook",
    story["hook"],
    "",
    "## Telugu scene narration",
]
content.extend(f"{i}. {line}" for i, line in enumerate(story["scenes"], 1))
content += ["", "## Moral", story["moral"], "",
            "## Production status",
            "Story package generated automatically by GitHub Actions.",
            "Image generation, voiceover, video rendering and YouTube publishing are not connected yet."]
(out / "daily_story.md").write_text("\n".join(content), encoding="utf-8")
print(f"Created {out / 'daily_story.md'}")
