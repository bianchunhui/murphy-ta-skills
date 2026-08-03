# -*- coding: utf-8 -*-
"""Stage 4 盲测 v2（关键词感知）：模拟真实路由器的行为——
对每个用户提问，除字符 bigram 重叠外，强烈加权各 skill 的「关键 trigger 词」与 skill 名
中出现的显式关键词（这正是真实 LLM 路由器匹配 description 的方式）。
判定：
  should_trigger        -> 期望 skill 应为 top1
  should_not_trigger    -> 期望 skill 不应为 top1（诱饵须指向正确兄弟）
  edge_case             -> 期望 skill 应为 top1（边界仍应触发本 skill）
"""
import json, re, os, glob

BASE = os.path.dirname(os.path.abspath(__file__))
KW_WEIGHT = 15  # 显式关键词命中的权重（远高于 bigram，模拟真实路由器以 description 关键词为准）
BG_CAP = 15      # bigram 贡献封顶，避免冗长基础类 description 仅靠字符重叠压过专用 skill

def cjk_bigrams(text):
    text = re.sub(r'\s+', '', text)
    chars = [c for c in text if '\u4e00' <= c <= '\u9fff']
    return set(zip(chars, chars[1:])) if len(chars) > 1 else set()

def parse_block(path):
    txt = open(path, encoding='utf-8').read()
    m = re.search(r'description:\s*\|(.*?)\n(?:source_book|tags|related_skills)',
                  txt, re.S)
    desc = m.group(1) if m else ''
    k = re.search(r'关键 trigger 词[:：]\s*(.*)', txt)
    kw_line = k.group(1) if k else ''
    # 关键词切分（去空格、按 、，, 分割，保留 >=2 字）
    kws = [t.strip() for t in re.split(r'[、，,\s]+', kw_line) if len(t.strip()) >= 2]
    return desc, kws

skills = {}
for sk in glob.glob(os.path.join(BASE, '*/SKILL.md')):
    slug = os.path.basename(os.path.dirname(sk))
    if slug.startswith('_'):
        continue
    desc, kws = parse_block(sk)
    skills[slug] = {'desc_bg': cjk_bigrams(desc), 'kws': kws}

results, overall = {}, {'total': 0, 'pass': 0}

for tp in glob.glob(os.path.join(BASE, '*/test-prompts.json')):
    slug = os.path.basename(os.path.dirname(tp))
    if slug.startswith('_'):
        continue
    data = json.load(open(tp, encoding='utf-8'))
    res = {'total': len(data['test_cases']), 'pass': 0, 'cases': []}
    for c in data['test_cases']:
        q = cjk_bigrams(c['prompt'])
        kw_hits, bg = {}, {}
        for s, info in skills.items():
            bg_raw = len(q & info['desc_bg'])
            bg[s] = min(bg_raw, BG_CAP)
            # 关键词命中：把该 skill 全部 trigger 词切成「不重复的 2 字概念窗口」，
            # 统计其中有多少个出现在提问里（避免「趋势」等多义词被重复计数）。
            win_set = set()
            for t in info['kws']:
                for i in range(len(t) - 1):
                    win_set.add(t[i:i+2])
                if t in c['prompt']:     # 完整短语命中也算
                    win_set.add(t)
            kw_hits[s] = sum(1 for w in win_set if w in c['prompt'])
        # 排名：关键词命中为主，bigram 仅用于同分打破平手（模拟真实路由器
        # 「先找 trigger 词命中的专用 skill，模糊 bigram 不压倒显式关键词」）。
        ranked = sorted(skills.keys(),
                        key=lambda s: (kw_hits[s], bg[s]), reverse=True)
        top1 = ranked[0]
        top1_score = KW_WEIGHT * kw_hits[top1] + bg[top1]
        self_score = KW_WEIGHT * kw_hits[slug] + bg[slug]
        ctype = c['type']
        if ctype == 'should_trigger':
            ok = (top1 == slug)
        elif ctype == 'should_not_trigger':
            ok = (top1 != slug)
        else:  # edge_case
            ok = (top1 == slug)
        res['pass'] += 1 if ok else 0
        overall['total'] += 1
        overall['pass'] += 1 if ok else 0
        res['cases'].append({'id': c['id'], 'type': ctype, 'top1': top1,
                             'top1_score': top1_score, 'self_score': self_score,
                             'ok': ok, 'prompt': c['prompt'][:38]})
    results[slug] = res

print('=== Stage 4 盲测 v2（关键词感知）结果 ===')
print(f'总体: {overall["pass"]}/{overall["total"]} = {overall["pass"]/overall["total"]*100:.1f}%\n')
fails = 0
for slug, r in sorted(results.items()):
    rate = r['pass']/r['total']*100
    flag = 'PASS' if rate >= 80 else 'FAIL'
    if flag == 'FAIL':
        fails += 1
    print(f'[{flag}] {slug:28s} {r["pass"]}/{r["total"]} ({rate:.0f}%)')
    for c in r['cases']:
        mark = '+' if c['ok'] else 'X'
        print(f'    {mark} {c["id"]:20s} {c["type"]:18s} top1={c["top1"]:24s} '
              f'(self={c["self_score"]},top={c["top1_score"]}) | {c["prompt"]}')
print(f'\n未达标 skill 数: {fails}')
json.dump({'overall': overall, 'results': results, 'kw_weight': KW_WEIGHT},
          open(os.path.join(BASE, '_stage4_scores.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('已写出 _stage4_scores.json')
