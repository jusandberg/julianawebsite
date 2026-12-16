"""Build an ATS-friendly resume (one column, plain headings) as HTML->PDF and DOCX from one data source."""
import html, sys
D = {
 'name':'Juliana Dos Santos',
 'contact':'Ottawa, ON | ju.sandberg@gmail.com | (613) 558-0683 | julianadossantos.ca | linkedin.com/in/julianadossantos2019',
 'title':'Senior Talent Development Leader',
 'summary':'Talent development leader in high-growth tech who designs talent and growth programs and builds the AI tools behind them. As a certified coach, I help leaders from ICs to VPs guide their teams through change, including AI transformation, with clear governance and accountability that strengthen organizational effectiveness.',
 'highlights':['Cut new-hire ramp time from 9 months to 4',
               '84% of managers saw their people’s skills grow after the Emerging Leaders Program',
               '125+ emerging leaders developed',
               '3,500+ employees reached across programs'],
 'skills':[('Leadership development','pathways, manager playbooks, onboarding frameworks, capability building, coaching, facilitation'),
           ('AI governance and adoption','responsible-use guidelines, human-in-the-loop oversight design, risk-based review, AI literacy and adoption programs'),
           ('AI design and automation','agentic workflows (Claude Code, reusable skills), AI agents and practice simulations, custom GPTs, ChatGPT, Claude, Gemini'),
           ('Data and measurement','learning analytics, survey design, feedback systems, measurement strategy'),
           ('Executive partnership','needs diagnosis, stakeholder alignment, influence without authority'),
           ('Tools and delivery','Articulate 360 (Rise, Storyline), Skilljar, Tettra, Vyond, Descript, LMS platforms, SCORM, blended learning, cohort programs')],
 'jobs':[
  ('Senior Program Manager (L&D), Leadership Development','StackAdapt','Jul 2024 – Present',[
    'Lead leadership development for every level, from individual contributors to vice presidents.',
    'Own the leadership development strategy, delivered globally including APAC, and partner with senior leaders to find development gaps and set priorities.',
    'Co-design learning experiences with the L&D team across career pathways, People Team programs, and leadership development.',
    'Built AI fluency, adoption and governance into every program I run, with 98% completion of the first AI learning programs, and use ChatGPT, Claude and Gemini to build programs faster.',
    'Lead the monthly People Team town hall for 70+ people, including preparing the senior leadership OKRs, priorities and culture activities.',
    'Delivered the Emerging Leaders Program to 125+ graduates. 84% of their managers saw growth in people skills such as feedback and emotional intelligence, and participants rated the program 95% for value of time spent, with 97% likely to recommend it.']),
  ('Revenue Onboarding Program Manager (L&D)','Shopify','Feb 2024 – Jul 2024',[
    'Led the redesign and expansion of revenue onboarding during a period of fast growth and change.',
    'Built AI-powered agents and simulated "playgrounds" where new hires could practice real work scenarios before going live.',
    'Agreed onboarding priorities with revenue leaders and partner teams, balancing the new-hire experience with business requirements.',
    'Built metrics and new-hire feedback loops so changes to onboarding were based on data.']),
  ('L&D Program Manager','Shopify','Mar 2023 – Feb 2024',[
    'Led a team of 5 in L&D and gained sign-off across departments for organization-wide changes to onboarding.',
    'Reduced onboarding ramp time from 9 months to 4 months through a redesigned development system.',
    'Improved employee performance metrics by 20% across programs impacting 500+ employees.',
    'Found the skill gaps slowing new hires down and rebuilt the curriculum and digital learning around them.']),
  ('Program Manager, QA, Education & Resources','Shopify','Oct 2021 – Mar 2023',[
    'Led a team of 8 in quality assurance, setting quality standards and coaching the team.',
    'Turned quality data into coaching, assessing 1,000+ interactions and contributing to a 70% increase in leaders’ coaching skills.',
    'Set up 25+ feedback loops with leaders so quality findings reached the people who could act on them.',
    'Published monthly, quarterly and annual reports that shaped operational and development priorities.',
    'Created leadership and development resources with subject-matter experts.',
    'Linked quality patterns to employee and customer outcomes to make the case for fixes across teams.']),
  ('Social Services Worker','Pinecrest Queensway Community Health Centre','2013 – 2021',[
    'Supported diverse community members through program delivery, advocacy, and individualized planning, building deep skills in communication, empathy, and facilitation.',
    'Registered Social Service Worker (RSSW) with the Ontario College of Social Workers and Social Service Workers, in good standing.'])],
 'certs':['AI Governance: Fundamentals, ITU Academy (International Telecommunication Union)',
          'CPTD® (Certified Professional in Talent Development), Association for Talent Development',
          'Integrative Development Coach, Mind Rebel Academy',
          'ATD® Master Instructional Designer, Association for Talent Development',
          'ATD® Instructional Design Certificate, Association for Talent Development',
          'EQ-i 2.0® and EQ 360® Practitioner',
          'CAPM®, Project Management Institute',
          'Data Analytics Certificate, Juno College',
          'UX Design Certificate, Juno College'],
 'education':['Bachelor of Education, Linguistics and Literature, Unioeste, Brazil, 2006',
              'Social Services Worker Diploma, Algonquin College, 2013'],
 'languages':'English, Portuguese',
 'work':'julianadossantos.ca: New Managers program case study, AI Craft Framework, AI oversight lesson, Co-intelligence at work',
}
e=html.escape
def to_html():
    h=['<!DOCTYPE html><html><head><meta charset="utf-8"><title>Juliana Dos Santos Resume</title><style>',
       '@page{size:Letter;margin:0.55in 0.65in}body{font-family:Arial,"Liberation Sans",Helvetica,sans-serif;font-size:10pt;line-height:1.3;color:#000;margin:0}',
       'h1{font-size:18pt;margin:0}h2{font-size:11pt;text-transform:uppercase;letter-spacing:.04em;border-bottom:1px solid #000;margin:11px 0 5px;padding-bottom:2px}',
       'p{margin:3px 0}ul{margin:2px 0 5px 18px;padding:0}li{margin:1px 0}.job{margin-top:6px;break-inside:avoid}.jt{font-weight:bold}</style></head><body>',
       f'<h1>{e(D["name"])}</h1><p>{e(D["title"])}</p><p>{e(D["contact"])}</p>',
       f'<h2>Summary</h2><p>{e(D["summary"])}</p>',
       '<h2>Key results</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in D['highlights'])+'</ul>',
       '<h2>Skills</h2><ul>'+''.join(f'<li><b>{e(a)}:</b> {e(b)}</li>' for a,b in D['skills'])+'</ul>',
       '<h2>Experience</h2>']
    for t,c,d,bs in D['jobs']:
        h.append(f'<div class="job"><p class="jt">{e(t)}</p><p>{e(c)} | {e(d)}</p><ul>'+''.join(f'<li>{e(b)}</li>' for b in bs)+'</ul></div>')
    h+=['<h2>Certifications</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in D['certs'])+'</ul>',
        '<h2>Education</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in D['education'])+'</ul>',
        f'<h2>Languages</h2><p>{e(D["languages"])}</p>',
        f'<h2>Portfolio</h2><p>{e(D["work"])}</p></body></html>']
    return ''.join(h)
def to_docx(path):
    from docx import Document
    from docx.shared import Pt, Inches
    doc=Document()
    for s in doc.sections: s.left_margin=s.right_margin=Inches(0.65); s.top_margin=s.bottom_margin=Inches(0.55)
    st=doc.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(10)
    p=doc.add_paragraph(); r=p.add_run(D['name']); r.bold=True; r.font.size=Pt(18)
    doc.add_paragraph(D['title']); doc.add_paragraph(D['contact'])
    def H(t): doc.add_heading(t,level=2)
    def B(t,bold=None):
        p=doc.add_paragraph(style='List Bullet')
        if bold: p.add_run(bold+': ').bold=True
        p.add_run(t)
    H('Summary'); doc.add_paragraph(D['summary'])
    H('Key results'); [B(x) for x in D['highlights']]
    H('Skills'); [B(b,a) for a,b in D['skills']]
    H('Experience')
    for t,c,d,bs in D['jobs']:
        p=doc.add_paragraph(); p.add_run(t).bold=True
        doc.add_paragraph(f'{c} | {d}'); [B(x) for x in bs]
    H('Certifications'); [B(x) for x in D['certs']]
    H('Education'); [B(x) for x in D['education']]
    H('Languages'); doc.add_paragraph(D['languages'])
    H('Portfolio'); doc.add_paragraph(D['work'])
    for s in doc.styles:
        try:
            if s.font is not None: s.font.name='Arial'
        except Exception: pass
    doc.save(path)
if __name__=='__main__':
    out=sys.argv[1]
    open(out+'.html','w').write(to_html()); to_docx(out+'.docx')
