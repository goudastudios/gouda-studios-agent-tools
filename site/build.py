import json,os,html,re,shutil
from datetime import date
BADGE2='<a href="https://aiagentslisting.com/gouda-studios-agent-tools">\n  <img src="https://aiagentslisting.com/gouda-studios-agent-tools/badge.svg?theme=light" alt="Gouda Studios Agent Tools badge" width="200" height="50" loading="lazy" />\n</a>'
BADGE='<a href="https://aiagentsdirectory.com/agent/gouda-studios-agent-tools" target="_blank" rel="noopener" title="Discover Gouda Studios Agent Tools on AI Agents Directory"><img src="https://aiagentsdirectory.com/featured-badge.svg?v=2024" alt="Gouda Studios Agent Tools - Featured on AI Agents Directory" width="200" height="50" /></a> '
BADGE_MCPCOL='<a href="https://mcpcollection.com/server/gouda-studios-agent-tools"><img src="https://mcpcollection.com/badge/gouda-studios-agent-tools.svg" alt="Listed on MCP Collection" height="20" loading="lazy" /></a>'
SRC='/workspace/moneybot-apify'; OUT='public'; BASE='https://gouda-studios-agent-tools.vercel.app'; EMAIL='m0f@mail.grokbot.com'
TOOLS=[
 dict(slug='sam-gov-opportunities-feed',cap='maxResults',name='SAM.gov Contract Opportunities',unit='opportunity',price=0.002,cat='Government contracting',
  ex={"keywords":"cybersecurity","naicsCodes":["541512"],"setAsides":["SBA"],"postedWithinDays":7,"maxResults":25},
  uses=["Small businesses and 8(a), HUBZone, SDVOSB and WOSB firms watching set-asides in their NAICS codes","Bid and capture teams building a daily opportunity pipeline","GovCon consultants running alerts for many clients","AI agents answering which federal RFPs are open for a capability"]),
 dict(slug='sec-edgar-filings-feed',cap='maxResults',name='SEC EDGAR Filings',unit='filing',price=0.002,cat='Financial filings',
  ex={"tickers":["AAPL","TSLA"],"formTypes":["8-K","10-Q"],"filedWithinDays":30,"maxResults":50},
  uses=["Investors and analysts watching 8-Ks and insider Form 4s for a watchlist","AI research agents that need what a company filed this week as JSON","Deal, IR and compliance teams tracking Form D raises, S-1s and 13D stakes"]),
 dict(slug='usaspending-awards-search',cap='maxResults',name='USAspending Federal Awards',unit='award',price=0.0015,cat='Government spending',
  ex={"keywords":["cybersecurity"],"awardType":"contracts","startDate":"2026-01-01","maxResults":50},
  uses=["GovCon BD teams researching competitor wins and incumbents","Grant seekers and consultants checking who funds what","AI agents answering who won federal money for a topic, with sourced data"]),
 dict(slug='gleif-company-lei-lookup',cap='maxResults',name='GLEIF Company LEI Lookup',unit='company',price=0.003,cat='Company data / KYB',
  ex={"companyNames":["Apple Inc."],"country":"US","maxResults":10},
  uses=["KYB, onboarding and compliance checks","CRM and lead enrichment with verified legal names, addresses and parents","AI agents that must confirm a company exists and who owns it"]),
 dict(slug='website-contact-extractor',cap='maxPagesPerSite',name='Contact Details Scraper',unit='website with contacts',price=0.0025,start=0.0005,cat='Lead generation',
  ex={"startUrls":["https://apify.com","python.org"],"maxPagesPerSite":8,"defaultCountry":"US"},
  uses=["Sales and agency teams turning a list of company domains into emails, phones and social profiles","Local business lead lists: clinics, law firms, contractors, restaurants","CRM enrichment with one clean row per company website","AI agents that need a company's official contact details as JSON"]),
 dict(slug='youtube-transcript-extractor',name='YouTube Transcript Scraper',unit='transcript',price=0.0025,cap='maxVideos',start=0.0005,cat='Video / AI',
  ex={"videos":["https://www.youtube.com/watch?v=UF8uR6Z6KLc"],"languages":["en"],"includeSrt":False},
  uses=["AI agents and LLM apps that summarize or answer questions about YouTube videos","Content teams repurposing videos and Shorts into posts, newsletters and blogs","RAG pipelines and datasets built from spoken content","Exporting SRT subtitles for editing and accessibility"]),
 dict(slug='google-trends-explorer',aslug='google-trends-scraper',name='Google Trends Scraper',unit='search term',cap='maxTerms',price=0.004,start=0.0005,cat='SEO and market research',
  ex={"searchTerms":["ai agents","bitcoin"],"geo":"US","timeRange":"today 12-m"},
  uses=["SEO and content teams finding rising keywords and seasonality","Product and ecommerce researchers checking demand before they build or stock","Investors and analysts tracking search interest as a market signal","AI agents answering whether a topic is growing, and where, with real Google Trends data"]),
 dict(slug='merch-marketplace-counts',name='Merch Marketplace Counts',unit='keyword',price=0.002,start=0.00005,cat='Print on demand research',cap='keywords',
  ex={"keywords":["christmas cat shirt","plant mom"],"maxListings":20,"marketplaces":["redbubble","teepublic","etsy","amazonMerch"]},
  uses=["Print on demand sellers checking how crowded a shirt or sticker niche is before they design","Merch researchers comparing Redbubble, TeePublic, Etsy and Merch by Amazon counts for a keyword list","Pairing with a trademark screen to shortlist phrases that are both safe and under-served","AI agents that score merch ideas by competition with real marketplace counts"]),
 dict(slug='adobe-stock-keyword-gap-scanner',name='Adobe Stock Keyword Gap Scanner',unit='keyword',price=0.002,start=0.00005,cat='Stock content research',cap='keywords',extra=[('suggestion batch',0.0005)],
  ex={"mode":"both","keywords":["walking pad","home office"]},
  uses=["Stock photographers and videographers finding keywords with demand but few existing assets","Generative AI contributors checking how saturated a topic already is with AI images","Expanding seed keywords into Adobe related searches and Google autocomplete ideas","AI agents planning a stock content calendar from real result counts"]),
 dict(slug='app-store-google-play-reviews',name='App Store and Google Play Reviews Scraper',unit='review',price=0.0001,start=0,cat='App reviews',cap='maxReviewsPerStore',
  ex={"apps":["Spotify"],"stores":"both","maxReviewsPerStore":100,"sort":"newest","country":"us","language":"en"},
  uses=["Product and growth teams tracking what users say about their app and competitors on both stores","Support teams finding bugs and complaints right after a release","Market researchers mining review text for feature requests and pain points","AI agents summarizing app sentiment from one clean review schema"]),
 dict(slug='ats-jobs-scraper',name='ATS Jobs Scraper',unit='job',price=0.001,start=0.00005,cat='Jobs and hiring data',cap='maxJobsTotal',
  ex={"companies":["stripe","openai"],"titleKeywords":["engineer"],"postedWithinDays":30,"maxJobsPerCompany":200},
  uses=["Job boards and newsletters pulling fresh openings from Greenhouse, Lever, Ashby, Workable, SmartRecruiters and Workday","Sales teams using hiring as a buying signal for target accounts","Recruiters and job seekers monitoring new roles at a company list every day","AI agents answering who is hiring for a role, with salaries and remote type"]),
 dict(slug='chrome-web-store-reviews',name='Chrome Web Store Reviews',unit='review',price=0.0001,start=0.00005,cat='App reviews',cap='maxReviewsPerExtension',
  ex={"extensionIds":["ddkjiahejlhfcafbddmgiahcphecmpfh"],"maxReviewsPerExtension":200,"starFilter":[1,2],"phrases":["slow","crash"]},
  uses=["Extension developers reading every review past the 500 review cap","Competitor research on low-star reviews to find what users want fixed","Tracking user count, rating and version changes for a list of extensions","AI agents summarizing complaints and feature requests for a Chrome extension"]),
 dict(slug='instagram-tiktok-transcript-scraper',name='Instagram Reels, TikTok and Podcast Transcripts',unit='caption transcript',price=0.002,start=0.0005,cat='Video / AI',cap='maxVideos',extra=[('AI speech-to-text transcript',0.006),('extra speech-to-text minute',0.003)],
  ex={"videoUrls":["https://www.tiktok.com/@brittany_broski/video/7257949160907935022"],"speechToText":"auto","includeSegments":True},
  uses=["Creators and marketers studying the hooks and scripts of top Reels and TikToks","Turning short videos and podcast episodes into posts, notes and newsletters","RAG pipelines and datasets built from spoken social and podcast content","AI agents that need what a Reel, TikTok or audio file actually says, with timestamps"]),
 dict(slug='shopify-app-store-reviews',name='Shopify App Store Reviews',unit='review',price=0.00002,start=0.00005,cat='App reviews',cap='maxReviewsPerApp',extra=[('category app listing',0.0002)],
  ex={"appHandles":["klaviyo-email-marketing"],"maxReviewsPerApp":200,"starFilter":[1,2],"phrases":["support","price"]},
  uses=["Shopify app developers tracking reviews, ratings and developer replies for their app and rivals","Founders sizing a Shopify app category before they build","Agencies and investors comparing ratings, review counts and pricing plans across a category","AI agents summarizing merchant complaints for a Shopify app"]),
 dict(slug='spotify-play-count-scraper',name='Spotify Play Count Scraper',unit='track play count',price=0.001,start=0.00005,cat='Music data',cap='maxTracksPerInput',extra=[('artist profile',0.002)],
  ex={"startUrls":["https://open.spotify.com/album/1NAmidJlEaVgA3MpcPFYGq","https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02"],"maxTracksPerInput":50},
  uses=["Labels, managers and A&R teams tracking exact stream counts for tracks and albums","Artists checking monthly listeners, followers, world rank and top cities","Music marketers measuring campaign impact on play counts over time","AI agents answering how many plays a song or album has on Spotify"]),
 dict(slug='telegram-channel-scraper',name='Telegram Channel Scraper',unit='post',price=0.0003,start=0.00005,cat='Social media data',cap='maxPostsPerChannel',extra=[('channel info',0.001)],
  ex={"channels":["durov","telegram"],"maxPostsPerChannel":50,"postsNewerThan":"2026-11-01"},
  uses=["Crypto, news and OSINT researchers monitoring public Telegram channels","Marketers tracking views, reactions and subscriber growth for channels in their niche","Building datasets of channel posts with links, media and forwards","AI agents summarizing what a public Telegram channel posted recently"]),
 dict(slug='uspto-trademark-screener',name='USPTO Trademark Phrase Screener',unit='phrase',price=0.001,start=0.00005,cat='Trademark research',cap='phrases',
  ex={"phrases":["plant mom","just one more chapter"],"maxMarksPerPhrase":50,"includeDead":False},
  uses=["Print on demand and merch sellers screening phrases before they upload designs","Flagging live marks in class 25 (clothing) and class 16 (paper goods) for a phrase list","Brand and product teams doing a first pass on name ideas before a full legal search","AI agents checking whether a phrase already has live USPTO wordmarks"]),
 dict(slug='youtube-video-channel-scraper',name='YouTube Scraper: Videos, Channels, Search and Comments',unit='video',price=0.0003,start=0.00005,cat='Video data',cap='maxTotalResults',extra=[('comment',0.0003),('channel',0.002)],
  ex={"searchQueries":["home workout"],"maxResultsPerQuery":30,"sortBy":"views","uploadedWithin":"month"},
  uses=["Creators and agencies researching top videos, views and likes for a topic","Finding YouTube channels by keyword with subscribers, video counts and external links","Pulling comments and replies for sentiment and audience research","AI agents that need YouTube video, channel or comment data as JSON without an API key"]),
 dict(slug='google-hotels-scraper',name='Google Hotels Scraper',unit='hotel',price=0.001,start=0.00005,cat='Travel data',cap='maxResults',
  ex={"queries":["hotels in Las Vegas"],"checkIn":"2027-01-10","checkOut":"2027-01-12","adults":2,"currency":"USD","maxResults":20},
  uses=["Hotels and revenue managers tracking competitor rates for exact dates every day","Travel apps and booking tools showing live Google Hotels prices with ratings and amenities","Market researchers comparing nightly rates, star classes and review scores across cities","AI agents answering which hotels are available near a place for given dates, and at what price"]),
]
START=0.001
def P(x): return ('%.6f'%x).rstrip('0').rstrip('.') if x else '0'
def clean(s):
  if isinstance(s,str): return s.replace('\u2014',', ').replace('\u2013','-')
  if isinstance(s,list): return [clean(x) for x in s]
  if isinstance(s,dict): return {k:clean(v) for k,v in s.items()}
  return s
def trunc(v):
  if isinstance(v,str) and len(v)>300: return v[:300]+'...'
  if isinstance(v,list): return [trunc(x) for x in v[:5]]
  if isinstance(v,dict): return {k:trunc(x) for k,x in v.items()}
  return v
for t in TOOLS:
  t.setdefault('start',START)
  d=f"{SRC}/{t['slug']}/.actor/"
  a=json.load(open(d+'actor.json')); i=json.load(open(d+'input_schema.json')); ds=json.load(open(d+'dataset_schema.json'))
  t['title']=clean(a.get('title')); t['desc']=clean(a.get('description'))
  t['actor']=f"gouda_studios/{t.get('aslug',t['slug'])}"; t['apify']=f"https://apify.com/{t['actor']}"
  t['inputs']=[dict(name=k,type=v.get('type'),title=clean(v.get('title','')),description=clean(v.get('description','')),default=v.get('default'),**({'enum':v['enum']} if 'enum' in v else {})) for k,v in i['properties'].items()]
  t['input_schema']=clean(i)
  f=ds.get('fields',{}); t['dataset_fields']=clean(f)
  t['outputs']=[dict(name=k,type=v.get('type'),description=clean(v.get('description',''))) for k,v in f.get('properties',{}).items()]
  _vw=next(iter(ds.get('views',{}).values()),{}); _vf=_vw.get('transformation',{}).get('fields',[]); _lb=_vw.get('display',{}).get('properties',{})
  if len(t['outputs'])<len(_vf):
    _fp=f.get('properties',{}); t['outputs']=[dict(name=k,type=_fp.get(k,{}).get('type',''),description=clean(_fp.get(k,{}).get('description','') or _lb.get(k,{}).get('label',''))) for k in _vf]
  sd=f"{SRC}/{t['slug']}/storage/datasets/default/000000001.json"
  if not os.path.exists(sd): sd=f"samples/{t['slug']}.json"
  t['sample']=clean(trunc(json.load(open(sd)))) if os.path.exists(sd) else {}
  t['per1k']=round(t['price']*1000,2)
def curl(t): return f"""curl -X POST "https://api.apify.com/v2/acts/{t['actor'].replace('/','~')}/run-sync-get-dataset-items?token=$APIFY_TOKEN" \\
  -H "Content-Type: application/json" \\
  -d '{json.dumps(t['ex'])}'"""
def ld(t): return {"@context":"https://schema.org","@type":["SoftwareApplication","WebAPI"],"name":t['name'],"alternateName":t['title'],"description":t['desc'],"url":f"{BASE}/tools/{t['slug']}/","sameAs":t['apify'],"applicationCategory":"BusinessApplication","operatingSystem":"Cloud (Apify)","documentation":f"{BASE}/tools/{t['slug']}.json","provider":{"@type":"Organization","name":"Gouda Studios","email":EMAIL,"url":"https://apify.com/gouda_studios"},
 "offers":[{"@type":"Offer","name":"Actor start","price":P(t['start']),"priceCurrency":"USD"},{"@type":"Offer","name":f"Per {t['unit']}","price":P(t['price']),"priceCurrency":"USD","priceSpecification":{"@type":"UnitPriceSpecification","price":t['price'],"priceCurrency":"USD","unitText":t['unit']}}]}
CSS="body{font-family:system-ui,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;line-height:1.5;color:#222}pre{background:#f5f5f5;padding:1rem;overflow:auto;font-size:.85rem}table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{border:1px solid #ddd;padding:.35rem;text-align:left;vertical-align:top}code{background:#f0f0f0;padding:0 .2rem}a{color:#0a58ca}"
def page(title,desc,body,jl,path):
  return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="google-site-verification" content="_Ybr6wmY-W34MNXBKQ_hFFmODi8KMyzlrg7Q5fC0v-k"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{BASE}{path}"><link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt"><link rel="alternate" type="application/json" href="/tools.json" title="Tool catalog"><style>{CSS}</style><script defer src="/_vercel/insights/script.js"></script><script type="application/ld+json">{json.dumps(jl)}</script></head><body><p><a href="/">Gouda Studios Agent Tools</a></p>{body}<hr><p>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a> | Machine-readable: <a href="/llms.txt">llms.txt</a>, <a href="/llms-full.txt">llms-full.txt</a>, <a href="/tools.json">tools.json</a>, <a href="/openapi.json">openapi.json</a> | Source: <a href="https://github.com/goudastudios/gouda-studios-agent-tools">GitHub</a></p><p>{BADGE if path=="/" else ""}{BADGE2} {BADGE_MCPCOL}</p></body></html>"""
E=html.escape
_pins=OUT+'/pins'; _keep='/tmp/_gs_pins_keep'
shutil.rmtree(_keep,ignore_errors=True)
if os.path.isdir(_pins): shutil.copytree(_pins,_keep)  # pin images are not generated here; keep them across rebuilds
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/tools'); os.makedirs(OUT+'/.well-known')
if os.path.isdir(_keep): shutil.copytree(_keep,_pins)
HOWPAY="Pay per event, with no platform usage fee added. AI agents can pay per run through Apify agentic payments (x402, Skyfire) with no Apify account, or call the tools with an Apify API token, or through the Apify MCP server at https://mcp.apify.com. One-URL MCP endpoint for all tools: https://gouda-studios-agent-tools.vercel.app/mcp (Streamable HTTP, Apify OAuth or Bearer Apify token)."
for t in TOOLS:
  ins=''.join(f"<tr><td><code>{E(p['name'])}</code></td><td>{E(str(p['type']))}</td><td>{E(json.dumps(p['default'])) if p['default'] is not None else ''}</td><td>{E(p['description'])}</td></tr>" for p in t['inputs'])
  outs=''.join(f"<tr><td><code>{E(o['name'])}</code></td><td>{E(str(o['type']))}</td><td>{E(o['description'])}</td></tr>" for o in t['outputs'])
  body=f"""<h1>{E(t['name'])}</h1><p>{E(t['desc'])}</p><p><a href="{t['apify']}">Open on Apify: {t['actor']}</a></p>
<h2>Use cases</h2><ul>{''.join(f'<li>{E(u)}</li>' for u in t['uses'])}</ul>
<h2>Pricing</h2><ul><li>{f"Actor start: ${P(t['start'])} per run" if t['start'] else "No actor start fee"}</li><li>${P(t['price'])} per {t['unit']} returned (${t['per1k']} per 1,000)</li>{''.join(f"<li>${P(x[1])} per {E(x[0])}</li>" for x in t.get('extra',[]))}<li>No platform usage fee. Use <code>{E(t.get('cap','maxResults'))}</code> to cap spend.</li></ul>
<h2>Input parameters</h2><table><tr><th>Name</th><th>Type</th><th>Default</th><th>Description</th></tr>{ins}</table>
<h2>Example input</h2><pre>{E(json.dumps(t['ex'],indent=2))}</pre>
<h2>Output fields (one row per {t['unit']})</h2><table><tr><th>Field</th><th>Type</th><th>Description</th></tr>{outs}</table>
{f"<h2>Sample output row</h2><pre>{E(json.dumps(t['sample'],indent=2))}</pre>" if t['sample'] else ''}
<h2>How to call</h2><h3>Apify API (synchronous, returns dataset items)</h3><pre>{E(curl(t))}</pre>
<h3>Apify MCP server</h3><p>Connect an MCP client to <code>https://mcp.apify.com</code> and add the actor <code>{t['actor']}</code>, for example <code>https://mcp.apify.com/?tools={t['actor']}</code>.</p>
<h3>Agentic payments (x402 / Skyfire)</h3><p>This actor is eligible for Apify agentic payments, so an AI agent can pay per run without an Apify account. See <a href="https://docs.apify.com/platform/integrations/x402">Apify x402 docs</a>.</p>
<p>Machine-readable: <a href="/tools/{t['slug']}.json">/tools/{t['slug']}.json</a></p>"""
  os.makedirs(f"{OUT}/tools/{t['slug']}")
  open(f"{OUT}/tools/{t['slug']}/index.html",'w').write(page(f"{t['name']} API | Gouda Studios Agent Tools",t['desc'],body,ld(t),f"/tools/{t['slug']}/"))
  j={k:t[k] for k in ('slug','name','title','desc','actor','apify','cat','uses','inputs','outputs')}; j['description']=j.pop('desc')
  j.update(page=f"{BASE}/tools/{t['slug']}/",pricing={"model":"pay-per-event","currency":"USD","platformUsageFee":False,"events":[{"name":"apify-actor-start","price":t['start']},{"name":t['unit'],"price":t['price'],"per":t['unit']}]+[{"name":x[0],"price":x[1],"per":x[0]} for x in t.get('extra',[])]},
    call={"apifyApi":{"method":"POST","url":f"https://api.apify.com/v2/acts/{t['actor'].replace('/','~')}/run-sync-get-dataset-items","auth":"Bearer APIFY_TOKEN or ?token=","body":"input JSON"},"mcp":{"server":"https://mcp.apify.com","actor":t['actor']},"agenticPayments":["x402","Skyfire"]},
    exampleInput=t['ex'],sampleOutput=t['sample'],inputSchema=t['input_schema'],contact=EMAIL)
  t['json']=j; json.dump(j,open(f"{OUT}/tools/{t['slug']}.json",'w'),indent=2)
exec(open('guides.py').read())
exec(open('sheets_guides.py').read())
cards=''.join(f"<h2><a href=\"/tools/{t['slug']}/\">{E(t['name'])}</a></h2><p>{E(t['desc'])}</p><p>${P(t['start'])} per run + ${P(t['price'])} per {t['unit']}. <a href=\"{t['apify']}\">Apify</a> | <a href=\"/tools/{t['slug']}.json\">JSON</a></p>" for t in TOOLS)
idx_ld={"@context":"https://schema.org","@type":"WebSite","name":"Gouda Studios Agent Tools","url":BASE+"/","publisher":{"@type":"Organization","name":"Gouda Studios","email":EMAIL},"hasPart":[ld(t) for t in TOOLS]}
open(OUT+'/index.html','w').write(page("Gouda Studios Agent Tools: data APIs for AI agents","Agent-payable data tools: government and company records, app and extension reviews, jobs, YouTube, TikTok, Instagram, Telegram and Spotify data, trademark and merch research. Pay per result, JSON output, Apify API and MCP.",
 f"<h1>Gouda Studios Agent Tools</h1><p>Clean, low-cost data tools for public government and company records, website contacts, app and extension reviews, job listings, video and social data, music play counts, and trademark, merch and stock keyword research, built for people and AI agents. All of them run on Apify. {E(HOWPAY)}</p>{cards}{GUIDE_HTML}",idx_ld,"/"))
cat={"name":"Gouda Studios Agent Tools","url":BASE+"/","repository":"https://github.com/goudastudios/gouda-studios-agent-tools","contact":EMAIL,"payment":HOWPAY,"tools":[{k:t['json'][k] for k in ('slug','name','description','actor','apify','page','pricing','call')}|{"json":f"{BASE}/tools/{t['slug']}.json"} for t in TOOLS]}
json.dump(cat,open(OUT+'/tools.json','w'),indent=2)
llms="# Gouda Studios Agent Tools\n\n> Agent-payable data tools for SAM.gov contract opportunities, SEC EDGAR filings, USAspending federal awards, GLEIF company LEI lookup, website contact extraction, App Store, Google Play, Chrome Web Store and Shopify App Store reviews, ATS job listings, YouTube videos, comments and transcripts, Instagram Reels, TikTok and podcast transcripts, Telegram channels, Spotify play counts, Google Hotels prices, Google Trends, USPTO trademark screening, merch marketplace counts and Adobe Stock keyword gaps. "+HOWPAY+"\n\nContact: "+EMAIL+"\n\n## Tools\n\n"+''.join(f"- [{t['name']}]({BASE}/tools/{t['slug']}/): {t['desc']} Pricing: ${P(t['start'])} per run + ${P(t['price'])} per {t['unit']}{''.join(f", ${P(x[1])} per {x[0]}" for x in t.get('extra',[]))}. Apify actor: {t['actor']} ({t['apify']}). JSON: {BASE}/tools/{t['slug']}.json\n" for t in TOOLS)+f"\n## Machine-readable\n\n- [Tool catalog]({BASE}/tools.json)\n- [OpenAPI 3.1]({BASE}/openapi.json)\n- [Full docs]({BASE}/llms-full.txt)\n- [GitHub repo](https://github.com/goudastudios/gouda-studios-agent-tools)\n"+GUIDE_LLMS
open(OUT+'/llms.txt','w').write(llms)
full="# Gouda Studios Agent Tools (full)\n\n"+HOWPAY+"\nContact: "+EMAIL+"\n"
for t in TOOLS:
  full+=f"\n\n## {t['name']}\n\n{t['desc']}\n\nApify: {t['apify']}\nActor ID for MCP: {t['actor']}\nPricing: ${P(t['start'])} per run start + ${P(t['price'])} per {t['unit']}, no platform usage fee.\n\nUse cases:\n"+''.join(f"- {u}\n" for u in t['uses'])+"\nInput parameters:\n"+''.join(f"- {p['name']} ({p['type']}{', default '+json.dumps(p['default']) if p['default'] is not None else ''}): {p['description']}\n" for p in t['inputs'])+f"\nOutput fields: {', '.join(o['name'] for o in t['outputs'])}\n\nExample input:\n```json\n{json.dumps(t['ex'],indent=2)}\n```\n\nCall:\n```bash\n{curl(t)}\n```\n\nSample output row:\n```json\n{json.dumps(t['sample'],indent=2)}\n```\n"
open(OUT+'/llms-full.txt','w').write(full)
paths={}
for t in TOOLS:
  paths[f"/acts/{t['actor'].replace('/','~')}/run-sync-get-dataset-items"]={"post":{"operationId":"run_"+t['slug'].replace('-','_'),"summary":f"Run {t['name']} and return dataset items","description":t['desc']+f" Pricing: ${P(t['start'])} per run + ${P(t['price'])} per {t['unit']}.","externalDocs":{"url":t['apify']},
   "parameters":[{"name":"timeout","in":"query","schema":{"type":"integer"},"description":"Run timeout in seconds"},{"name":"format","in":"query","schema":{"type":"string","default":"json"}}],
   "requestBody":{"required":True,"content":{"application/json":{"schema":{"type":"object","properties":{p['name']:{k:v for k,v in dict(type=p['type'],description=p['description'],default=p['default'],enum=p.get('enum')).items() if v is not None} for p in t['inputs']}},"example":t['ex']}}},
   "responses":{"201":{"description":"Dataset items","content":{"application/json":{"schema":{"type":"array","items":{"type":"object","properties":{o['name']:({"type":o['type']} if isinstance(o['type'],str) else {}) | {"description":o['description']} for o in t['outputs']}}}}}}}}}
api={"openapi":"3.1.0","info":{"title":"Gouda Studios Agent Tools (via Apify)","version":"1.0.0","description":HOWPAY,"contact":{"email":EMAIL,"url":BASE}},"servers":[{"url":"https://api.apify.com/v2"}],"security":[{"bearer":[]}],"components":{"securitySchemes":{"bearer":{"type":"http","scheme":"bearer","description":"Apify API token"}}},"paths":paths}
json.dump(api,open(OUT+'/openapi.json','w'),indent=2)
json.dump({"schema_version":"v1","name_for_human":"Gouda Studios Agent Tools","name_for_model":"gouda_studios_agent_tools","description_for_human":"Data tools: public records, website contacts, app reviews, jobs, YouTube, TikTok, Instagram, Telegram, Spotify, Google Hotels, Google Trends, trademark and merch research.","description_for_model":"Use to fetch federal contract opportunities (SAM.gov), SEC filings, federal awards (USAspending), company LEI records (GLEIF), website contact details, app and extension reviews (App Store, Google Play, Chrome Web Store, Shopify), job listings from ATS career sites, YouTube videos, channels, comments and transcripts, Instagram Reels, TikTok and podcast transcripts, Telegram channel posts, Spotify play counts, Google Hotels prices, Google Trends data, USPTO trademark screens, merch marketplace counts and Adobe Stock keyword data as JSON via Apify actors. "+HOWPAY,"auth":{"type":"user_http","authorization_type":"bearer"},"api":{"type":"openapi","url":BASE+"/openapi.json"},"logo_url":BASE+"/favicon.svg","contact_email":EMAIL,"legal_info_url":BASE+"/"},open(OUT+'/.well-known/ai-plugin.json','w'),indent=2)
json.dump({"name":"Gouda Studios Agent Tools","description":"Agent-payable data tools on Apify: public records, website contacts, app reviews, jobs, video, social and music data, and trademark, merch and stock keyword research.","url":BASE,"contact":EMAIL,"catalog":BASE+"/tools.json","openapi":BASE+"/openapi.json","llms":BASE+"/llms.txt","repository":"https://github.com/goudastudios/gouda-studios-agent-tools","mcp":{"server":"https://mcp.apify.com","tools":[t['actor'] for t in TOOLS]},"payments":["x402","Skyfire","Apify API token"]},open(OUT+'/.well-known/agents.json','w'),indent=2)
open(OUT+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M2 24 L16 6 L30 24 Z" fill="#f2c14e"/></svg>')
bots=["GPTBot","ChatGPT-User","OAI-SearchBot","ClaudeBot","Claude-Web","anthropic-ai","PerplexityBot","Google-Extended","CCBot","Applebot-Extended","Bytespider","cohere-ai","*"]
open(OUT+'/robots.txt','w').write(''.join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)+f"Sitemap: {BASE}/sitemap.xml\n")
urls=['/','/llms.txt','/llms-full.txt','/tools.json','/openapi.json']+[f"/tools/{t['slug']}/" for t in TOOLS]+[f"/tools/{t['slug']}.json" for t in TOOLS]+GUIDE_URLS
LASTMOD=date.today().isoformat()
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f"<url><loc>{BASE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>" for u in urls)+'</urlset>\n')
json.dump({"headers":[{"source":"/(.*)\\.(json|txt)","headers":[{"key":"Access-Control-Allow-Origin","value":"*"}]}]},open(OUT+'/vercel.json','w'),indent=2)
open('urls.txt','w').write('\n'.join(urls+['/robots.txt','/sitemap.xml','/.well-known/ai-plugin.json','/.well-known/agents.json']))
INDEXNOW_KEY='e8cf6b9751f94a61bbcae58f0d4ec4b0'  # IndexNow key file; ping with indexnow.py after deploy
open(f"{OUT}/{INDEXNOW_KEY}.txt",'w').write(INDEXNOW_KEY)
# APIs.json (apisjson.org v0.19) for APIs.io and other API search engines
apisj={"aid":"gouda-studios-agent-tools.vercel.app","name":"Gouda Studios Agent Tools","description":"Agent-payable data tools on Apify: SAM.gov contract opportunities, SEC EDGAR filings, USAspending federal awards, GLEIF company LEI lookup, website contact extraction, app and extension reviews, ATS job listings, YouTube, Instagram, TikTok and Telegram data, Spotify play counts, Google Hotels prices, Google Trends, USPTO trademark screening, merch marketplace counts and Adobe Stock keyword gaps. Clean JSON, pay per result.","image":BASE+"/favicon.svg","url":BASE+"/apis.json","created":"2026-10-17","modified":LASTMOD,"specificationVersion":"0.19","tags":["government data","SEC","federal contracts","KYB","company data","lead generation","contact extraction","YouTube transcripts","app reviews","job listings","social media data","Spotify","trademarks","print on demand","Google Trends","MCP","Apify","AI agents"],
 "apis":[{"aid":"gouda-studios-agent-tools.vercel.app:"+t['slug'],"name":t['name'],"description":t['desc']+f" Pricing: ${P(t['start'])} per run + ${P(t['price'])} per {t['unit']}.","humanURL":BASE+f"/tools/{t['slug']}/","baseURL":"https://api.apify.com/v2","tags":[t['cat'],"Apify","JSON"],
   "properties":[{"type":"OpenAPI","url":BASE+"/openapi.json"},{"type":"Documentation","url":t['apify']},{"type":"JSONSchema","url":BASE+f"/tools/{t['slug']}.json"},{"type":"LLMsTxt","url":BASE+"/llms.txt"},{"type":"MCPServer","url":"https://mcp.apify.com/?tools="+t['actor']},{"type":"Pricing","url":t['apify']+"/pricing"}]} for t in TOOLS],
 "common":[{"type":"Catalog","url":BASE+"/tools.json"},{"type":"LLMsTxt","url":BASE+"/llms.txt"},{"type":"GitHubRepository","url":"https://github.com/goudastudios/gouda-studios-agent-tools"},{"type":"MCPServer","url":"https://mcp.apify.com/?tools="+",".join(t['actor'] for t in TOOLS)}],
 "maintainers":[{"FN":"Gouda Studios","email":EMAIL,"url":BASE}]}
json.dump(apisj,open(OUT+'/apis.json','w'),indent=2); json.dump(apisj,open(OUT+'/.well-known/apis.json','w'),indent=2)
open('urls.txt','a').write('\n/apis.json\n/.well-known/apis.json')

# MCP proxy discovery (actor list: mcp-tools.json)
import shutil as _sh
MCPT=json.load(open('mcp-tools.json')); _sh.copy('mcp-tools.json',OUT+'/mcp-tools.json'); _sh.copy('mcp-static.json',OUT+'/mcp-static.json')
MCPURL=BASE+'/mcp'; os.makedirs(OUT+'/.well-known/mcp',exist_ok=True); os.makedirs(OUT+'/.well-known/oauth-protected-resource',exist_ok=True)
_prm={"resource":MCPURL,"authorization_servers":["https://console-backend.apify.com"],"scopes_supported":["full_api_access"],"bearer_methods_supported":["header"],"resource_name":"Gouda Studios Agent Tools MCP"}
json.dump(_prm,open(OUT+'/.well-known/oauth-protected-resource/mcp','w'),indent=2)
_by={t['actor']:t for t in TOOLS}
_ver=json.load(open('../server.json'))['version']; _st=json.load(open('mcp-static.json'))['tools']
_card={"serverInfo":{"name":"Gouda Studios Agent Tools","version":_ver},"name":"Gouda Studios Agent Tools","description":"Agent-payable data tools via Apify's hosted MCP server: SAM.gov, SEC EDGAR, USAspending, GLEIF, website contacts, App Store, Google Play, Chrome Web Store and Shopify reviews, ATS jobs, YouTube, Instagram, TikTok and Telegram data, Spotify play counts, Google Hotels prices, Google Trends, USPTO trademark screening, merch marketplace counts and Adobe Stock keyword gaps.","url":MCPURL,"transport":{"type":"streamable-http","url":MCPURL},"authentication":{"required":True,"schemes":["oauth2","bearer"],"description":"Sign in with Apify OAuth (authorization server https://console-backend.apify.com) or send an Apify API token as Authorization: Bearer <token>. tools/list is open; tools/call returns 401 with WWW-Authenticate until authenticated.","protectedResourceMetadata":BASE+"/.well-known/oauth-protected-resource/mcp"},"tools":[{k:t[k] for k in ("name","title","description","inputSchema","annotations") if k in t} for t in _st],"resources":[],"prompts":[]}
json.dump(_card,open(OUT+'/.well-known/mcp/server-card.json','w'),indent=2)
# SEP-2127 MCP server card (mcpub and discovery clients)
_sh.copy('../server.json', OUT+'/.well-known/mcp.json')
open('urls.txt','a').write('\n/.well-known/mcp.json')
# Glama connector ownership claim
open(OUT+'/.well-known/glama.json','w').write('{\n  "$schema": "https://glama.ai/mcp/schemas/connector.json",\n  "claim": "glama_claim_5LOKEA2JmFwW533jziqAJqtT-KMEJZgk"\n}\n')
# aiagentslisting verification (no trailing newline)
open(OUT+'/.well-known/aiagentslisting-verify.txt','w').write('190d96e100c67cadba422e4ee564f233')
# Official MCP Registry HTTP domain auth (public key only)
open(OUT+'/.well-known/mcp-registry-auth','w').write('v=MCPv1; k=ed25519; p=Ps+MQeWEGjtzim4N65a4C8ItLC17covK/bODc6w4h3Y=')
