"""Lock the Character, Lock the Look — make.fun entry program.
Writes one reusable AI-video character-consistency formula to /output/entry.txt.
"""
import os

ENTRY = "LOCKED LOOK—Pip, original 9yo lighthouse kid. 8 anchors verbatim: round face,amber eyes,left-cheek mole,black bob+red clip,teal coat #0E7C86,mustard scarf,navy shorts,3-heads-tall.\n1 SHEET: front/side/back/3-4+smile/frown/surprise/shout, flat light,same outfit; pick hero. LoRA/adapter if supported; else sheet+hero reference/shot, strength .75-.9.\n2 TEMPLATE:'[anchors],[action],[place],[WS/MS/CU 35mm],[light],flat cel,thick outline.' Negative:'new face/hair/outfit,extra fingers,morph,text.' Lock seed,wardrobe/props/bg palette; cut on action,match eyeline/direction.\n3 VOICE: one actor/clone,child alto,150wpm,same mic. Dialogue first,12 chars/s,.3s pauses; lip-sync A/E/O/M. Ambience-24dB,music-18dB duck-6 under speech,SFX on contact.\n4 FINISH: gen720p; reject drift/hex>6/flicker; reroll seed+1,inpaint face,deflicker,12>24fps,upscale2x last. Export1080x1920 H.264 12Mbps,AAC192k,captions.\nFIX:drift>raise ref .05;swap>anchors first;mushy mouth>shorten line;flicker>deflicker first."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
