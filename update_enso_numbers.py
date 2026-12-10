with open('stitch/code.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace initial HTML card numbers
html = html.replace('<span id="envLaNinaMonths" class="font-headline-md text-headline-md text-secondary font-semibold">30</span>',
                    '<span id="envLaNinaMonths" class="font-headline-md text-headline-md text-secondary font-semibold">26</span>')

html = html.replace('<span id="envNeutralMonths" class="font-headline-md text-headline-md text-on-surface font-semibold">18</span>',
                    '<span id="envNeutralMonths" class="font-headline-md text-headline-md text-on-surface font-semibold">22</span>')

# Replace JS fallback ternary logic
target_js_1 = "document.getElementById('envLaNinaMonths').textContent = m.la_nina_month_count || 30;"
repl_js_1 = "document.getElementById('envLaNinaMonths').textContent = (m.la_nina_month_count !== undefined) ? m.la_nina_month_count : 26;"
html = html.replace(target_js_1, repl_js_1)

target_js_2 = "document.getElementById('envNeutralMonths').textContent = m.neutral_month_count || 18;"
repl_js_2 = "document.getElementById('envNeutralMonths').textContent = (m.neutral_month_count !== undefined) ? m.neutral_month_count : 22;"
html = html.replace(target_js_2, repl_js_2)

with open('stitch/code.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated code.html initial markup and JS fallback to exact project values: 26 and 22.')
