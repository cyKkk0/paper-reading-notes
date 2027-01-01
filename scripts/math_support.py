"""Preserve TeX before Markdown interprets backslashes or underscores."""
import html
import re
from pathlib import Path


def enable_math(md):
    def inline(state, silent):
        pos = state.pos
        for start, end in ((r'\(', r'\)'), (r'\[', r'\]'), ('$$', '$$'), ('$', '$')):
            if not state.src.startswith(start, pos):
                continue
            offset = pos + len(start)
            if offset >= state.posMax or (start == '$' and state.src[offset].isspace()):
                return False
            for match in re.finditer(re.escape(end), state.src[offset:state.posMax]):
                stop = offset + match.start()
                if stop == offset or (stop > 0 and state.src[stop-1] == '\\' and not end.startswith('\\')):
                    continue
                tex = state.src[offset:stop]
                if start == '$' and ('\n' in tex or tex[-1].isspace() or (stop+1 < state.posMax and state.src[stop+1].isdigit())):
                    continue
                if not silent:
                    tok = state.push('tex_math', '', 0)
                    tok.content = tex
                    tok.meta = {'display': start in ('$$', r'\[')}
                state.pos = stop + len(end)
                return True
            return False
        return False

    def block(state, start, end, silent):
        line = state.src[state.bMarks[start]+state.tShift[start]:state.eMarks[start]].strip()
        opener = next((x for x in ('$$', r'\[') if line.startswith(x)), None)
        if not opener or state.is_code_block(start):
            return False
        closer = '$$' if opener == '$$' else r'\]'
        first = line[len(opener):]
        if first.endswith(closer):
            content = first[:-len(closer)]
            last = start
        else:
            lines = [first]
            for last in range(start+1, end):
                s = state.src[state.bMarks[last]+state.tShift[last]:state.eMarks[last]]
                if s.rstrip().endswith(closer):
                    lines.append(s.rstrip()[:-len(closer)])
                    break
                lines.append(s)
            else:
                return False
            content = '\n'.join(lines)
        if silent:
            return True
        token = state.push('tex_math', '', 0)
        token.content = content.strip()
        token.meta = {'display': True}
        token.block = True
        token.map = [start, last+1]
        state.line = last+1
        return True

    def render(tokens, idx, options, env):
        t = tokens[idx]
        env['has_math'] = True
        tex = html.escape(t.content)
        if t.meta['display']:
            return '<div class="tex-math">\\[' + tex + '\\]</div>\n'
        return '<span class="tex-math">\\(' + tex + '\\)</span>'

    md.inline.ruler.before('escape', 'tex_math', inline)
    md.block.ruler.before('fence', 'tex_math', block, {'alt': ['paragraph', 'reference', 'blockquote', 'list']})
    md.renderer.rules['tex_math'] = render


def math_assets():
    vendor = Path(__file__).resolve().parent.parent / 'vendor'
    js = (vendor / 'tex-svg-full.js').read_text(encoding='utf-8')
    # Keep the bundled license in the distributable and standalone page.
    license_text = (vendor / 'MATHJAX-LICENSE').read_text(encoding='utf-8')
    config = r'''window.MathJax = {tex: {packages: {'[-]': ['require','autoload','html']}, inlineMath: [['\\(','\\)']], displayMath: [['\\[','\\]']]}, svg: {fontCache: 'local'}, options: {ignoreHtmlClass: '.*', processHtmlClass: 'tex-math', enableMenu: false}, startup: {typeset: true}};'''
    # HTML parser must not encounter a literal closing script tag inside JS.
    js = re.sub(r'</script', r'<\\/script', js, flags=re.I)
    return '<!-- MathJax 3.2.1\n'+license_text.replace('--','—')+' -->\n<script>'+config+'</script>\n<script>'+js+'</script>'
