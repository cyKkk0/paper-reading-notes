#!/usr/bin/env python3
"""Build a standalone HTML note from trusted Markdown and visualization snippets."""
import argparse
import base64
import html
import mimetypes
from pathlib import Path
from urllib.parse import unquote, urlsplit
from markdown_it import MarkdownIt
from math_support import enable_math, math_assets

CSS = '''*{box-sizing:border-box}body{margin:0;background:#f7f8fa;color:#20262e;font:16px/1.8 system-ui,sans-serif}main{max-width:1100px;margin:auto;padding:32px;display:grid;grid-template-columns:220px minmax(0,1fr);gap:32px}nav{position:sticky;top:24px;align-self:start;max-height:90vh;overflow:auto;font-size:14px}nav a{display:block;color:#526273;text-decoration:none;margin:5px 0;overflow-wrap:anywhere}article{background:white;border:1px solid #e1e5eb;border-radius:16px;padding:32px;min-width:0;overflow-wrap:anywhere}h1,h2,h3{line-height:1.4;scroll-margin-top:20px}h2{border-bottom:1px solid #e1e5eb;padding-bottom:8px}a{color:#087e87}img,svg{max-width:100%;height:auto}pre{overflow:auto;background:#f0f3f6;padding:12px;border-radius:8px}code{font-family:monospace}table{border-collapse:collapse;width:100%;display:block;overflow:auto}td,th{border:1px solid #dce2e8;padding:7px 12px;text-align:left}blockquote{border-left:3px solid #0c8d87;margin-left:0;padding-left:16px;color:#526273}.visualization{border:1px solid #e0e5e9;border-radius:14px;padding:20px;margin:20px 0;background:#fff}.visualization input[type=range]{width:100%;accent-color:#0c8d87}@media(max-width:760px){main{display:block;padding:12px}nav{position:static;margin:12px}article{padding:18px}}'''

def build(src, dst):
    md = MarkdownIt('commonmark', {'html': False}).enable('table')
    enable_math(md)
    original_fence = md.renderer.rules['fence']
    original_image = md.renderer.rules['image']
    def fence(tokens, idx, options, env):
        token = tokens[idx]
        if token.info.strip() == 'visualization':
            return '<section class="visualization">'+token.content+'</section>\n'
        return original_fence(tokens, idx, options, env)
    def image_rule(tokens, idx, options, env):
        token = tokens[idx]
        url = token.attrGet('src') or ''
        parts = urlsplit(url)
        if parts.scheme == 'data' and url.startswith('data:image/'):
            pass
        elif not parts.scheme and not parts.netloc and parts.path:
            path = (src.parent / unquote(parts.path)).resolve()
            if not path.is_relative_to(src.parent.resolve()) or not path.is_file():
                raise ValueError(f'Missing or out-of-directory image: {url}')
            mime = mimetypes.guess_type(path.name)[0] or ''
            if not mime.startswith('image/'):
                raise ValueError(f'Not an image: {url}')
            token.attrSet('src', f'data:{mime};base64,'+base64.b64encode(path.read_bytes()).decode())
        else:
            raise ValueError(f'Offline HTML requires local images: {url}')
        return original_image(tokens, idx, options, env)
    md.renderer.rules['fence'] = fence
    md.renderer.rules['image'] = image_rule
    env = {}; tokens = md.parse(src.read_text(encoding='utf-8'), env)
    toc=[]; title=src.stem
    for i,t in enumerate(tokens):
        if t.type=='heading_open':
            label=tokens[i+1].content; anchor=f'section-{len(toc)+1}'
            t.attrSet('id',anchor); toc.append((t.tag, anchor, label))
            if t.tag=='h1' and title==src.stem: title=label
    nav=''.join(f'<a style="padding-left:{max(0,int(tag[1])-2)*12}px" href="#{a}">{html.escape(label)}</a>' for tag,a,label in toc)
    body=md.renderer.render(tokens, md.options, env)
    assets = math_assets() if env.get('has_math') else ''
    page=f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; connect-src \'none\'; base-uri \'none\'; form-action \'none\'"><title>{html.escape(title)}</title><style>{CSS}.tex-math{{overflow-wrap:normal}}div.tex-math{{overflow-x:auto}}mjx-container svg{{max-width:none}}</style></head><body><main><nav aria-label="目录"><strong>目录</strong>{nav}</nav><article>{body}</article></main>{assets}</body></html>'
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_text(page,encoding='utf-8')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('markdown',type=Path); p.add_argument('-o','--output',type=Path); a=p.parse_args(); src=a.markdown.resolve(); dst=(a.output or src.with_suffix('.html')).resolve()
    if dst==src: p.error('output must differ from Markdown source')
    build(src,dst); print(dst)
