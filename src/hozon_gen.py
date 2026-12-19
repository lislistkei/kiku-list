# 「保存した曲」のページ（写真に保存していた動画の曲。2026/12/20〜）を作る。
# hozon_works.txt / hozon_videos.tsv だけで作る（ほかのページから借りない）。make_site.py の前に実行する。
import json
from pathlib import Path
D = Path(__file__).parent
NEW = {}
for l in (D/'hozon_works.txt').read_text(encoding='utf-8').splitlines():
    if not l.strip() or l.startswith('#'): continue
    k, comp, title, part, q, rng, point, trivia = l.split('|')
    if not title.startswith('『'): title, part = part.strip('「」'), title  # 作品名がないものは、曲名を大きく・ジャンルを小さく
    NEW[k] = dict(c=comp, w=title, p=part, pt=point, tr=trivia)
for l in (D/'hozon_videos.tsv').read_text(encoding='utf-8').splitlines():
    if not l.strip(): continue
    k, vid, ln, ch = l.split('\t'); NEW[k].update(id=vid, len=ln, ch=ch)
assert all('id' in w for w in NEW.values()), [k for k, w in NEW.items() if 'id' not in w]
S = [
 ('musical', 'ミュージカル', '劇団四季と、ブロードウェイ・ロンドンの名曲', [['', 'h-lk-endless h-phantom h-hardsolo']]),
 ('opera', 'オペラと歌曲', 'Opera Rara（めずらしいオペラを録音しているイギリスの団体）の動画から', [['', 'h-rondine h-trebizonde h-spyres h-boccanegra h-belraggio h-dolce h-casa']]),
 ('jpop', 'J-POP', 'ロックとアイドルソング', [['', 'h-supershine h-hachamecha']]),
 ('world', '洋楽とそのほか', '洋楽・イギリスの行進曲・早口の歌', [['', 'h-topworld h-runrabbit h-grenadiers h-nations']]),
]
sections=[dict(id=s, t=t, lead=l, g=[[n, r.split()] for n, r in g]) for s, t, l, g in S]
used=[k for s in sections for g in s['g'] for k in g[1]]
assert sorted(used)==sorted(NEW) and len(used)==len(set(used))
data = json.dumps(dict(works=NEW, sections=sections, about={}, kind='保存した曲',
                       weakSections=[], stapleSections=[]), ensure_ascii=False, separators=(',', ':'))
TIPS = '''<h2>このリストについて</h2>
    <ul>
      <li><b>iPhone の写真に保存していた動画のスクショ</b>から、曲を書き出しました（2026年11〜12月に保存したもの）。</li>
      <li>保存した動画そのものが見つからないときは、<b>同じ曲の公式の動画</b>にしています。カードの豆知識に、何を保存していたかを書いています。</li>
      <li>「（推定）」と書いたものは、たしかではありません。</li>
      <li>聴いたら「聴いた」のハンコと「好き・ふつう・苦手」を押すと、ほかのリストと同じように記録に残ります。</li>
    </ul>'''
tpl = (D/'page_template.html').read_text(encoding='utf-8')
html = (tpl.replace('__TITLE__', '保存した曲 聴くリスト')
           .replace('__EYEBROW__', '写真に保存していた動画の曲を、YouTubeで')
           .replace('__LEAD__', 'iPhone にスクショで残していた歌や曲を、ジャンルごとにまとめました。ミュージカル、オペラ、J-POP、洋楽まで。見出しをタップすると開きます。')
           .replace('__TIPS__', TIPS)
           .replace('曲名・作曲家・ことばで探す（例：ショパン、運動会、のだめ）', '曲名・歌手・ことばで探す（例：四季、ロッシーニ、カーペンターズ）')
           .replace('__DATA__', data))
(D/'hozon-playlist.html').write_text(html, encoding='utf-8')
print('works', len(NEW), 'sections', len(sections))
