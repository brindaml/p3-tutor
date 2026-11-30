import re
t = open('.claude/skills/teach/references/lesson-template.html').read()
css = t[t.index('  <style>'):t.index('</style>') + 8]
script = t[t.index('<script>\n'):t.rindex('</script>') + 9]
body = open('drafts/body.txt').read()

def check(m):
    label, q, opts, ans = m.group(1), m.group(2), m.group(3).strip().split('\n'), m.group(4)
    li = ''
    for o in opts:
        flag, text, why = [x.strip() for x in o.split('|')]
        why = why.replace('"', '&quot;')
        li += f'  <li><button type="button" data-correct="{"true" if flag == "+" else "false"}" data-why="{why}">{text}</button></li>\n'
    return f'''<div class="check" data-check>
<span class="label">{label}</span>
<p>{q}</p>
<ul class="choices">
{li}</ul>
<p class="feedback" aria-live="polite"></p>
<details><summary>Show the answer</summary><p>{ans}</p></details>
</div>'''

body = re.sub(r'\[\[CHECK ([^\n]*)\n([^\n]*)\n(.*?)\nANS (.*?)\]\]', check, body, flags=re.S)
html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="p3-minutes" content="30">
  <meta name="p3-objective" content="O3">
  <title>What your agent can see, save and look up</title>
{css}
</head>
<body>
<main>
{body}
</main>
{script}
</body>
</html>
'''
open('drafts/0001-context-and-memory.html', 'w').write(html)
v = re.sub(r'<(script|style).*?</\1>', '', html, flags=re.S)
print(len(re.sub(r'<[^>]+>', ' ', v).split()))
