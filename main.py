import os

# One locked cast, one locked sound, one locked look: 989 characters.
TEXT = """CAST-LOCK Kling 3.0 Omni Elements+voice bind, ElevenLabs, Suno, CapCut. 1080x1920 9:16, 24fps, Pixar 3D, soft warm light, seed 73041 all clips.
1 SHEET once: front/3-4/profile/full-body Milo (small orange tabby, huge green eyes, blue knit scarf)+unlit/gold lantern; save @Milo/@Lantern, never re-describe.
Template '@Milo+[action]+[place/weather]+[camera move], Pixar 3D, soft warm light, no text/extra limbs/morph/flicker/scarf recolor.'
2 Approve start still/scene; 5s, motion .4, creativity .3, one action+move; last clean frame=next start. Drift=reject; reroll same seed+refs, change action only.
3 SOUND: one ElevenLabs voice 'Milo-warm' soft meow, rain -18dB, lantern chime, one Suno piano loop 72bpm C major ducked -12dB.
S1 '@Milo walks alone, gentle rain, unlit @Lantern, slow tracking.' S2 'same frame: @Lantern lights warm gold, rain to sparkles, push-in.' S3 '@Milo shares gold light with friends under one big umbrella, pull-back.'
Same Elements/seed/voice/piano/grade; H.264."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
