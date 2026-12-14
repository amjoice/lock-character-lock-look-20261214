import os

ENTRY = """LOCK THE LOOK
1 SHEET: Pip: round face,copper bob,teal hoodie,mustard scarf,3-head proportions,#0E7C86/#E9B44C. Front/side/back,6 expressions,poses=REF. Anchors: face,hair,outfit,palette,proportions.
2 SHOT: "[anchors],[one action],[camera:35mm push-in],[lighting:soft window],[style:flat 2D storybook]; seed42,REF/ID on; negative:new face/hair/clothes,extra fingers,morphing,text" 3-5s; from REF/last good frame.
3 CONTINUITY: Fixed seed,high REF weight,LoRA/adapter(15-30 imgs) if any. Lock wardrobe/props/set/eyeline/screen+light dir.; cut on movement,mask transitions:reaction close-up.
4 SOUND: One voice profile(age/pitch/pace)+one TTS/clone preset. Dialogue first,lip-sync phonemes,short lines. Ambience/place; music -12dB under voice; SFX only visible action,synced.
5 FINISH: Regen drift,never patch. Deflicker,upscale 2x,interpolate 24fps,grade to palette,export 1080p H.264,-14LUFS.
FIX drift:REF up,motion down; outfit:anchors+negative; lips:shorten/retime; flicker:CFG down,temporal on."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
