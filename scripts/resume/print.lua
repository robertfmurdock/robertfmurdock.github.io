-- Website navigation belongs on the website, not in downloaded resumes.
function Para(el)
  if #el.content == 1 and el.content[1].t == 'Link'
      and el.content[1].target == 'https://www.zegreatrob.com/Resume.pdf' then
    return {}
  end
end

function Meta(meta)
  meta.title = nil
  return meta
end

-- Start career history on page two, as in the previous PDF layout.
function Header(el)
  if pandoc.utils.stringify(el.content) == 'Career History' then
    if FORMAT == 'docx' then
      return {pandoc.RawBlock('openxml', '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'), el}
    end
  end
end

-- Keep the print layout explicit and reject missing or reordered markers.
function Pandoc(doc)
  if FORMAT ~= 'latex' then return doc end
  local blocks, phase = {}, 0
  local markers = {['Hire me if you want:'] = 1, ['Proficiencies'] = 2,
                   ['Career History'] = 3}
  local inserts = {
    '\\begin{lrbox}{\\resumeleft}\\begin{minipage}[t]{\\resumecolumnwidth}\\raggedright',
    '\\end{minipage}\\end{lrbox}\\begin{lrbox}{\\resumeright}\\begin{minipage}[t]{\\resumecolumnwidth}\\raggedright',
    '\\end{minipage}\\end{lrbox}\\resumeprintcolumns\\newpage'
  }
  for _, block in ipairs(doc.blocks) do
    local marker = block.t == 'Header' and markers[pandoc.utils.stringify(block.content)]
    if marker then
      if marker ~= phase + 1 then error('Resume layout markers missing or out of order') end
      phase = marker
      table.insert(blocks, pandoc.RawBlock('latex', inserts[phase]))
    end
    table.insert(blocks, block)
  end
  if phase ~= 3 then error('Resume layout markers missing or out of order') end
  doc.blocks = blocks
  return doc
end

-- Resolve the website's root-relative link for readers of downloaded files.
function Link(el)
  if el.target:sub(1, 1) == '/' then
    el.target = 'https://www.zegreatrob.com' .. el.target
  end
  return el
end
