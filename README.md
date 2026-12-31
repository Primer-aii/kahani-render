# Kahani Render

Kahani videos ko GitHub Actions par 20 parallel hisson mein render karta hai.

## Video render karna
1. Repo mein **Actions** kholo, phir **Video render**, phir **Run workflow**.
2. `film` mein folder ka naam likho (misaal: `paanch-minute-aur`), quality chuno, **Run** dabao.
3. Khatam hone par run ke page par neeche **Artifacts** se `FINAL-...` download karo (zip ke andar mp4). File 14 din rehti hai.

Pehli dafa `test-360p` chalao, taake pata chal jaye sab theek hai.

## Lambi film, kai parts mein
`film` mein parts tarteeb se likho: `watchman-1,watchman-2,watchman-3,watchman-4,watchman-5`. 20 machines parts mein lambai ke hisaab se bant jati hain. Aakhir mein har part alag bhi milta hai aur poori film bhi.

## Nayi film dalna
`films/film-ka-naam/` folder banao (sirf a-z, 0-9, - aur _):
- `film.py`: zaroori
- `awaaz.json` aur `mix.wav`: Claude banata hai. Na hon to workflow ready Hindi awaaz se khud bana leta hai.

## Kaise chalta hai
`tayyari` (jaghein aur sound) -> `render` (20 machines, har ek apna hissa) -> `jodo` (hisse jor kar sound lagana).

## Yaad rakho
- Public repo mein script, awaaz aur video sab log dekh sakte hain. Password ya key kabhi na daalo.
- GitHub ke rules Actions ko repo ke apne software project tak mehdood rakhte hain. Zyada istemal par account par pabandi lag sakti hai.
- Licences: `toi-histoire/LICENCES.md`

## OneTake Shorts (9:16, 3D)
Alag workflow: **Actions > OneTake render > Run workflow**. `film` mein `onetake/films/` ke folder ka naam. Video khatam hone par **Releases** mein `onetake-<film>` ke andar seedhi mp4 milti hai.
