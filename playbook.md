# @oldmoneylessons growth playbook

The weekly agent reads this first and updates it at the end of every run. It is the page's memory: what we know works, what we are testing, and the rules that never change.

## Mission
Grow a faceless Instagram page (plus other platforms and a newsletter) that blends market history with personal-finance lessons, and turn the audience into durable side income. Followers on Instagram are rented; the email list is owned, so every post should also feed the newsletter once it exists.

## Hard rules (never change these)
- FULLY AUTOMATED POSTING (owner, Dec 6: "after today everything workflow wise goes from research to creation to qc to live fully automated"): research, creation, all 6 QC rounds and scheduling run without asking the owner. A post that passes QC and compliance goes straight into the Buffer queue. A post that fails QC is fixed and rechecked, or shelved; it is never posted. Pace: 2 posts a day, 5+ days queued (Buffer paid plan, no 10-post cap).
- Still needs the owner's explicit approval: external outreach (collab or brand pitches, DMs, affiliate applications), new accounts, spending money. The Economic Signals hold was lifted by the owner on Dec 7: those posts go through normal QC and auto-scheduling.
- Post only to the Buffer channel named exactly "oldmoneylessons". Never any personal account.
- Education only. No stock, fund or crypto picks, no buy/sell calls, no forecasts. The owner works in a regulated industry and must stay compliant. Every caption ends with "Educational only, not financial advice."
- Every number comes from a source retrieved that run or from arithmetic actually run in Python. Never estimated or invented data. Source line on every image. Caveats on the image when a number could mislead.
- No automated comments, likes, follows or DMs. No buying followers. No spending money; recommend, and the owner decides.
- No movie stills, logos, copyrighted characters, photos of real people, or photorealistic AI images. Instagram AI label not needed for code-drawn charts (isAiGenerated false).
- Never copy other creators' or Reddit posts. Reddit and other pages are for spotting topics only.

## Standing permission (owner, Dec 6)
"Do this kind of thing without asking me from now on." You may fix and refresh already-scheduled posts without asking: re-render for brand or label changes, layout, safe-zone or typo fixes, swap the corrected images or video into the same Buffer post, and fix captions for accuracy, as long as the topic, the point of the post and the post time stay the same. Tell the owner afterwards in one line. Posting new QC-passed posts no longer needs approval (see Hard rules, fully automated posting). Still ask before deleting a post the owner made or spending money.

## The owner's standard (Dec 5, 2026): applies to every post, every week
Every post must meet the level of the Dec 2026 carousel and Reel samples (posts/2026-12-13-carousel, reels/2026-12_bestyears.mp4): rich dark visuals with thick lines and giant numbers; multiple slides where the story has more than one beat; Reels every week; high-quality real data; content that is genuinely interesting and surprising; a mix of current events and history. No filler posts to hit the count: if a post isn't at this level, rebuild it or replace it. If a week can't reach 7 posts at this standard, post fewer and say so in the report.

## No AI tells (owner, Dec 6: "Make sure reels and posts have zero signs of ai/ai slop, no dashes or other hints")
Applies to every image, Reel and caption. Part of QC round 6; a post that fails is fixed before it goes out.
- No em dashes or en dashes anywhere. Ranges use "to" ("1984 to 2025", "9 to 23 years"), never a dash or a hyphen between numbers. Normal hyphenated words ("40-year", "S&P 500") are fine.
- No stock AI phrases: "Here's the thing", "Let's dive in", "game-changer", "unlock", "the secret", "In today's world", "It's not X, it's Y", "buckle up", "the truth about". No rhetorical triplets for rhythm.
- Captions read like a person wrote them: plain sentences, varied length, no template symmetry. At most one emoji in a caption besides the ⌛ sign-off; none is fine.
- Visuals stay code-drawn charts and coin medallions; no generic AI imagery.
- Check: run a search for "–" and "—" and digit-hyphen-digit ranges in every caption and on-image string before scheduling.

## Per-frame design review (owner, Dec 6: "This is the level of attention to detail we need for each slide so it doesnt look like random ai crap")
Part of QC round 3. For EVERY slide and for Reel frames at the start, mid-animation, the moment each new element appears, and the final hold, write down an answer to each question; any "no" means rebuild before posting:
1. Is the one point instantly clear from this frame alone? (Sam vs Lee v2 failed: "Lee put in 3x more but ended behind" was not visible; v3 adds dashed money-put-in lines and a put-in vs growth bar finale.)
2. Is every highlight consistent and meaningful? If one person's window, line or number is highlighted, the other's is too, in its own color. Nothing is highlighted without a reason a viewer can name.
3. Is every word concrete? No vague phrases like "not always", "big", "a lot"; give the number ("ahead in 37 of 59 forty-year periods").
4. Is this the best possible visual for the comparison? Show what was put in vs what it became when money in vs money out is the point; side-by-side bars for final amounts; lines only for paths over time.
5. Color key: words naming each person wear that person's color.
6. Labels never touch axes, bars or each other; no isolated captions far from what they describe.

## Quality control: 6 rounds before anything reaches the owner
Errors caught on Dec 5 show why: a caption said today's price-to-income ratio was above the 2006 peak (3.5 vs 3.6: false); a caption called 1953 (-1%) a "terrible" year; a carousel chart paired 1928 with 2025's return because of a list wraparound (R[i-1] with i = 0). Each round below is a separate pass, written down, not a glance.
1. DATA RECHECK. Recompute every number on the image and in the caption with a separate, fresh script that reads the raw series (not the build script's variables). Assert each one matches. Check edge cases: first and last years, index wraparound, units (nominal vs after inflation), date ranges.
2. CLAIM AUDIT. List every factual sentence in the image text and caption. For each, write the evidence (number, source, computation). Comparatives and quantifiers ("most", "never", "higher than", "twice", "every", "terrible") must be checked literally. Soften or cut anything not fully supported.
3. VISUAL CHECK (spacing and formatting, owner Dec 6: "make sure to check for spacing and formatting"): no single word or number stranded on its own line; a number never split from its words ("3.8% / lasted 30" fails); hyphenated terms never broken ("post- / 2010" fails); year labels sit on their own line above their big number, never at the end of a sentence; side-by-side big numbers line up in columns across rows; no big empty gaps or crowded blocks; nothing touching the frame or footer. The template balances headline lines (text-wrap) but still look at every slide. ORIGINAL ROUND 3: Read each PNG at full size and at a third of size; for Reels, extract frames at 0s, middle and end. Look for overlaps, clipping, unreadable text, labels that don't match the data, and anything an axis or legend misstates.
4. CLARITY CHECK. Read as a first-time follower: is the point clear in 3 seconds? Any jargon? Does the headline match the chart?
5. INDEPENDENT REVIEW. Hand the final images, captions and raw data to a fresh reviewer that has not seen the work (a subagent with no prior context). Ask it to find factual errors, misleading framings, overclaims, typos and compliance problems. Fix everything it finds, then rerun rounds 1-3 on what changed.
6. COMPLIANCE AND CONSISTENCY. No advice, picks or forecasts; the education line is present; sources on every image; no personal details anywhere in the repo; no two posts this week or last making the same point; series numbering correct; dates and times correct in Buffer.
Log every error caught, and the round that caught it, in the Error log at the bottom. Report the count to the owner each week.

## What the audience has liked (owner feedback, Dec 2026)
- Chart-first, data-heavy posts from real data. Original analysis beats borrowed stats. Decorative icon posts read as "generic AI slop".
- Dark rich themes, thick glowing lines. White or cream backgrounds and thin lines look ugly.
- Big readable text. Numbered series (No. XX) are a hit.
- Clarity matters most: every post must make sense to a first-time reader in 3 seconds. Define jargon in plain words ("60% stocks and 40% bonds", not "60/40"; "households headed by someone under 40", not "young families"). Prefer a concrete side-by-side (1981 vs 2024 with dollars) over an abstract ratio line. Set up a myth in the headline, then bust it.
- Never publish two posts that make the same point with different numbers.

## Formats (Dec 2026 strategy update)
- CAROUSELS ARE THE DEFAULT for research posts: 3-5 slides. Slide 1 = hook with one giant number and "Swipe →" (no chart); slide 2 = the main chart; slide 3 = the twist or second chart; last slide = the one-line lesson plus "Save this" and "Follow" cards. Template: engine/carousel.py. Number slides "No. XX · 1/4". Captions say "Swipe →" near the top.
- REELS: at least 1 per week. A 10-15 second 1080x1920 MP4 where the line draws itself and the number counts up, ending on the punchline and "Follow for a chart from market history every day". Template: engine/reel.py (matplotlib + ffmpeg, -preset veryfast). Host under reels/ and post via Buffer as instagram type "reel" with shouldShareToFeed true. Reels are silent; tell the owner which ones would benefit from adding a trending sound in the app.
- QUIZ every week: a 2-slide Sounds Wrong true-or-false (question slide, answer slide).
- Single-image posts are fine for news posts and simple comparisons.

## Brand v4 "Old Money" (owner, Dec 5): distinct, never a copy of other pages
Our identity is a vintage financial document, deliberately unlike flat-navy pages with thin uppercase sans headlines, centered layouts, coral-teal gradients and emoji people (that look belongs to another account; never imitate it).
- Every image: a thin gold double "certificate" border with ✦ corner ornaments; gold letter-spaced series label top left with ✦; serif italic "No. XX · n/N" top right; headline in Lora, left-aligned, key phrase in gold italic (<em>); footer with the source on the left and the gold hourglass seal plus "Old Money Lessons" in small caps on the right. All built into omlib.page().
- Series keep their background colors (navy, green, oxblood, plum); gold is the constant on every post.
- Characters are gold coin medallions with an initial and name (v4story.coin), never emoji or drawings of people. Each character keeps one color through the whole post (coin, highlights and hero number).
- Hero numbers in Anton, left-aligned.
- Reels: built with engine/reelkit.py. The same gold border, series label at top, a brand bar along the bottom for the WHOLE Reel (gold rule, hourglass, "Old Money Lessons", @oldmoneylessons), and a 2-second end card with the hourglass, "Old Money Lessons", "A chart from market history, every day." and "Follow @oldmoneylessons" (built into engine/reel.py).
- Caption sign-off before the disclaimer: "⌛ Old Money Lessons: market history, one chart a day."
- Template: engine/v4story.py (story layout); example samples/V4_SAMPLE_1.png. engine/v3lib.py is retired.

## Scale rule (owner, Dec 6: "Why do log scales? Avg person wants to see the real diffs")
Never use log scales. Growth-of-$1 and price charts use a normal (linear) axis starting at $0 or 0%, so the real gap is visible: the line that ends at $493K towers over the one at $15K. Early decades will look flat; that's fine. If an early-period point matters (e.g. who led before 2010), make it in the text or a separate zoomed chart of that period, still on a linear axis. Put the moving year counter top-left so it never collides with line-tip labels.
ZOOM (owner idea, Dec 6): in Reels, growth lines use reelkit.ZoomFollow: the linear y-axis starts zoomed in on the early years and zooms out as values grow (it only expands), so viewers see who led early AND the real gap at the end. Use it for every animated growth or price line.
ZOOM-IN PANEL (owner request, Dec 6): on carousel charts where the early years are squashed, add a magnified inset of that period in the chart's empty upper-left (gold border, 'ZOOM: years' label, its tick labels on the RIGHT so they don't sit beside the main axis, a dashed box on the main chart marking the zoomed region). Shade the stretch the headline is about in the series' color. Example: queue/the-mix/mx02-us-vs-international/MX02_3.png (engine/mix02.py).

## Plain terms (owner, Dec 6: "What is big growth? Is that a common term")
Use the standard market term a reader could search for, never academic shorthand: "small-cap value" and "large-cap growth", not "small value" / "big growth"; "10-year Treasuries", not "bonds" alone. Define each in plain words on screen the first time (e.g. "Large-cap growth: big companies priced richly, often fast growers").
LEAD METER (owner liked trying it, Dec 6): for head-to-head stories, end the Reel with one bar per rolling 10-year stretch (above zero = first side ahead, below = second side), colored by series. Example: engine/reel_sv.py.

## Color key rule (owner, Dec 6): instantly understandable, every post
Whenever a post compares two or more things (U.S. vs international, stocks vs bonds, two people, two ages), each one gets ONE color and every word that names it wears that color:
- the label above or below a big number (v4story.hero now does this automatically),
- headline words that name it (<span style='color:...'>), and key words in callouts,
- chart lines are named AT THEIR ENDS in their color (no separate legend to decode); bars that matter get a colored name label; tick labels for highlighted bars take the bar's color,
- in Reels, counter labels are colored, payoff lines are colored by the thing they describe, and EVERY animated line carries its name riding its moving tip: use reelkit.TipLabels (owner loved this, Dec 6: "do that always").
- in carousel charts, EVERY line is named at its end in its color: use omlib.end_labels(ax, [(name, color, x_last, y_last), ...]) and leave room on the right. A chart with a legend box instead of end labels fails QC.
Goal (owner): someone flipping through instantly comprehends what they're looking at.
Gray is only for neutral context (sources, assumptions, axis numbers). QC round 4 (clarity) must check: can someone tell which color is which within 1 second, with no legend?

## Simplicity rules (owner, Dec 5): make each point simply and effectively
- ONE point per post. If it needs a paragraph to explain, split it or cut it.
- Few words, big text: story text at least 36px, at most about 25 words per text block, numbers highlighted in color.
- Tell it as a mini story where possible: named fictional characters as coin medallions, step by step, ending on one huge number.
- One hero number per slide, as large as fits.
- Charts only when they add something the story can't: thick bars, few labels, the characters labeled on the chart.

## Posting rhythm (owner, Dec 5)
FAVORITE FORMAT (owner, Dec 6: 'Love the price time series visualization, more like that'): animated ranked-bar races across many categories (like Prices vs pay since 2000: 12 categories growing from 0 to their % change, colored by whether they beat a reference like pay, with a dashed reference line labeled in its color). Make about 1-2 of these a week. Ideas: prices since 1990/2000 by category vs pay (BLS has 300+ CPI items); asset classes by decade; country stock markets since 1970 (MSCI via Novel Investor); S&P sectors; home prices by state (FHFA); wages by industry.
FORMAT MIX (owner, Dec 6): Reel-heavy for now, about 2/3 Reels: 5 Reels and 2 carousels a week. Reels for any story with one number that moves (a race, a counter, a crash and recovery); carousels for stories that need a table or several steps (FIRE backtests, asset-allocation deep dives). Revisit at about 10K followers (Reels lead on non-follower reach below ~50K followers; carousels catch up above).
REUSE STRONG PERFORMERS (owner likes this): any post in the top 20% by (saves + shares) per 1,000 reach gets a second life: a carousel becomes a Reel or a Reel becomes a carousel within 2 weeks, and the best ones are reposted with a new hook after 6-8 weeks. Log reuse in the experiment log.
PER-POST INSIGHTS LOOP: Buffer refreshes Instagram metrics about once a day (they can lag up to ~24h), so every post is reviewed 24-48h after it goes out, by the daily idea lab: reach, plays/views, likes, comments, saves, shares, follows if available. Record each in "Performance by series and time slot" (date, format, series, hook, time, reach, saves, shares, (saves+shares)/1k reach). Use it the same day: lead the next builds with the winning hook styles and series, and flag top performers for reuse. Watch time and skip rate are only in the Instagram app: ask the owner for a screenshot of a Reel's retention graph when a Reel clearly over- or under-performs.
WEEKLY CATEGORY MIX (updated Dec 6): each week aim for 1 FIRE, 1 Asset Allocation, 1 Population Trends, 1 Interest Rates or News vs. History, and the rest from Market History, True or False, Famous Investors, Money at the Movies, picking whatever performed best lately. Keep about 2/3 Reels (see FORMAT MIX). Reels: one simple story, lines labeled and color-coded, regular scale, no hook card, under about 17 seconds.
ECONOMIC SIGNALS (hold LIFTED by the owner, Dec 7: "Lift hold"): these now follow the normal flow. Status "ready" once all 6 QC rounds pass, then auto-scheduled like any other post. Still history only: show the full record of hits, misses and false signals, never say what happens next, and keep the caption line "Past signals, not a forecast."
PEOPLE COMPARISONS (owner, Dec 6: "sprinkle in more fake person to person comparison posts, people like those. But make them very high quality lessons backed by data, but simple to understand"): a core format, 5 to 6 of the ~14 weekly posts (2 a day since Dec 6: one main post plus one comparison or trial Reel; Buffer upgraded, no 10-post cap) (Reels or carousels), spread across the week and never two in a row. Two or three named fictional characters make ONE different choice and real historical data shows the outcome (e.g. FIRE No. 01: Ana retires at 65, Ben at 35). It is a style, not a series: use it inside the normal series (FIRE, Asset Allocation, Market History, Interest Rates).
Quality bar (all must hold, or the post is rebuilt):
- A real lesson: the difference between the characters teaches a money decision a reader faces (savings rate, start age, fees, mix, withdrawal rate, timing). No gimmick contrasts.
- Backed by data: every number from a sourced series or Python arithmetic on it; show the historical range across start years (worst, median, best), not one lucky path; assumptions on the image.
- Simple: one variable changes; one hero number per character; readable in 3 seconds; plain words; at most 3 slides of story plus a lesson slide, or a Reel under about 17 seconds.
- Look: characters are gold coin medallions (v4story.coin), each with one color for the whole post that every word naming them wears; never emoji or drawings of people.
- Ending: a "What this means" tradeoff, never "you should". Caption keeps "Educational only, not financial advice."
- Names: new pair each time unless continuing a story; don't reuse a name within 4 weeks.
NON-OBVIOUS TEST (owner, Dec 6, after deleting the Maya 10% vs Jay 50% Reel: "of course the 50pct is way better"): every comparison must have a result most viewers would guess wrong. Ask "would a first-time viewer predict the winner?" If yes, scrap it. Good: early 10-year investor beats late 30-year investor (STOP01); lower saver with low fees beats bigger saver with high fees; worst-timed buyer still beats the cash saver. Bad: more saving wins, earlier start wins, lower fee wins. Write every "why" sentence only from computed data. Daily idea lab: at least half of its ideas use this format. Weekly growth manager: schedule 5 to 6 a week. SL01 (start at 25 vs 35) and FEE01 (0.05% vs 1% fees) FAIL the non-obvious test: shelved, do not post. STOP01 first post deleted by owner for a re-cut (no end card, long hold); v2 is reels/2026-12-06_STOP01_early_stopper_v2.mp4. Idea bank: Maya saves 10% vs Jay 50% (FIRE No. 02); Sam starts at 25 vs Lee at 35, same $500 a month; 1% fee vs 0.05% fee over 30 years; retire in 1966 vs 1982 with the same average return (sequence risk); 100% stocks vs 60/40 through 2008; lump sum vs 5-year phase-in; holds through 2008 vs sells at the bottom and waits a year; 4% vs 3.5% withdrawal over 50 years; mortgage at 3% vs 7% on the same house (FRED MORTGAGE30US).

## Reel audio (owner, Dec 5)
Every Reel gets an original background track generated by engine/music.py (vary the chord progression, tempo 76-96 BPM and key each time so Reels don't all sound the same), muxed as AAC with ffmpeg. Never use downloaded or copyrighted music. In the weekly report, name the 1-2 strongest Reels where the owner should swap in a trending sound from the Instagram app.

## Content rules that grow the page
- Lead with a myth people believe, then bust it with data.
- Make it personal: "find your birth year", "what did your house cost in hours of work", "where would you have sold".
- One giant number per image: it must read at phone size in the feed.
- Tie to the calendar: CPI and jobs-report days, Fed meetings, earnings season, crash anniversaries (Oct 19 1987, Sept 29 2008, Oct 29 1929, Mar 2020), tax season, year-end.
- Recurring series to build: "Rates, explained" (mortgages, bonds, the Fed, the 30-year fixed) in the same history-and-data style. Purely educational: never about any firm, trading book or current trade.
- Captions ask one specific question ("Which year were you born in?") to drive comments in the first hour.
- Keep the profile grid looking curated: consistent covers per series.

## Growth tactics (recommend to the owner; never do engagement automatically)
- Pin the 3 best-performing posts to the profile (owner does this in the app).
- Collab posts with similar-sized history or finance pages once there is traction (owner approves each pitch).
- Pinterest and Threads as extra Buffer channels (owner decides; costs about $6 per channel per month).
- Newsletter link in bio and a "Comment CHART" keyword DM once beehiiv and ManyChat are set up.

## Measurement
Rank posts by saves + shares per 1,000 reach (not likes). Report the top and bottom post each week with a one-line reason, and compare formats (carousel vs single vs Reel vs quiz).

## Visual system (engine/ in this repo)
Copy engine/*.py to /home/claude/v2/ and run from there (paths are hardcoded). omlib.py has THEMES, page(), render(), gline(), fig(), style(), save(). 1080x1350, Playwright with /usr/bin/google-chrome --no-sandbox. Fonts: Lora 700 headlines, Anton big numbers, Inter body; text at least 24px, footer 22px.
Series and themes:
SERIES LABELS (owner, Dec 6: names must be plain so someone flipping through instantly knows the topic; no cute titles). Print exactly these labels on images:
- Market History (navy) [was The Long View]
- Famous Investors (green) [was Investor Files]
- News vs. History (oxblood) [was History Rhymes]
- True or False (plum) [was Sounds Wrong. It's True.]
- Early Retirement (FIRE) (teal) [was FIRE, Tested]
- Asset Allocation (slate) [was The Mix]
- Interest Rates [was Rates, Explained]
- Money at the Movies
Series numbering continues under the new labels. Older notes below may still use the old names; they mean the same series.
- The Long View (navy): long-run data, 1928-today.
- Sounds Wrong. It's True. (plum): counterintuitive truths, quizzes (2-slide: question, then answer).
- History Rhymes (oxblood): today's news against history. Use for the 2 news posts per week.
- Investor Files (forest green): famous investors and their numbers.
- The Mix (slate, added Dec 6 at the owner's request): asset allocation and historical returns. Stocks vs bonds vs cash mixes, AND what goes inside the stock side: U.S. vs international, emerging markets, small vs large, value vs growth, REITs, gold. Always say which index stands for each asset, the period, nominal or after inflation, and year-end vs intra-year. Engine: mix_research.py (1928-2025 stock/bond/cash), intl_data.py (1970-2025 S&P 500 and MSCI EAFE, MSCI EM from 1988).
- FIRE, Tested (teal; renamed from Freedom Math on Dec 6 at the owner's request): FIRE, financial independence and early retirement, tested against real history: savings rate vs years to independence, safe withdrawal rates over 40-50 year retirements, Coast FI, sequence risk for early retirees, what fees and taxes do to the timeline. Educational and generic only: never tell anyone when they can retire or what to do; always state the assumptions (real returns, 25x spending, no taxes or fees) on the image.
Gold rule tag with series name and "No. XX". Callout box with gold left border for the one-line lesson. Check every render with the Read tool, also at a third of size, for overlaps and clipped text.

## Series numbering (last used)
- Money at the Movies: 01 (Dec 18 idea lab: No. 01 Back to the Future's two 30-year jumps: Mae's fixed $1,000 pension from 1955 bought what $249 did by 1985, Gus's from 1985 what $454 did by 2015; since 1913 a fixed income lost half or more in 62 of 83 stretches of 30 years; chalk stick-figure Reel, queue/daily/2026-12-18-mm01-back-to-the-future, ready)
- Population Trends: 03 (Dec 19 idea lab: No. 03 Dee claims Social Security at 62 vs Vic at 70: Vic's total pulled ahead just after 80 (80.37, no return), and about 6 in 10 men and 7 in 10 women who reach 62 live past 80 (SSA 2023 period life table); chalk stick-figure Reel, queue/daily/2026-12-19-pt03-claim-62-vs-70, ready. Dec 12 idea lab: No. 02 about 1 in 4 men who reach 65 live to 90 vs life expectancy at birth 76, chalk stick-figure Reel, queue/daily/2026-12-12-pt02-live-to-90, ready; No. 01 65+ vs under-15 scheduled Dec 16)
- Economic Signals: 03 (Dec 20 idea lab: No. 03 Ivy and Jo sold stocks at the 8 new yield curve inversions since 1966; Ivy back after 17 months ended 72% ahead of holding ($759K vs $442K real), Jo after 24 months 37% behind ($278K); of 36 waits 21 beat holding (7 by under 4%), 15 trailed; chalk stick-figure Reel, queue/daily/2026-12-20-es03-yield-curve-wait, ready. Dec 13 idea lab: No. 02 real-time Sahm rule flagged all 9 recessions since 1960 but 8 times after the start (median 3 months in); most of the jobless rise came after it in 7 of 9; chalk stick-figure Reel, queue/daily/2026-12-13-es02-sahm-rule, ready. Dec 6: No. 01 consumer mood bottomed after every recession since 1978)
- Interest Rates: 03 (Dec 22 idea lab: No. 03 Ned Aug 1967 and Lou Mar 2002 both bought 10-year Treasuries at 5.28%; inflation then ran 6.2% vs 2.5% a year, so Ned trailed by 0.9 points a year and Lou beat it by 2.8; since 1953, buys at 4.5% to 5.5% beat inflation in 63 of 88 months, all 25 losers bought 1965 to 1968; chalk stick-figure Reel, queue/daily/2026-12-22-ir03-five-pct-yield, ready. Dec 9: No. 01 is 7.21% high?; Dec 8 idea lab: No. 02 stocks vs T-bills in Fed hiking cycles, Reel, queue/daily/2026-12-08-ir02-fed-hike-cycles, ready)
- Asset Allocation: 05 (Dec 24 idea lab: No. 05 Nora cuts stocks 80% to 20% over 40 years of saving vs Theo 20% to 80%, $10K a year real, 59 overlapping stretches 1928 to 2025: Theo ahead 38 of 59 (median $1.38M vs $1.07M) because balance-weighted he held 64% stocks vs her 37%; a steady 64% beat Theo 53 of 59; trade-off 20%+ loss year in last 5 years 14 vs 4 (1974, 2008, 2022 vs 2022), worst ending $557K vs $592K; chalk stick-figure Reel, queue/daily/2026-12-24-aa05-glide-path, ready. Dec 17 idea lab: No. 04 Ivy 100% stocks vs Owen 60/40, worst real result of any hold 1928 to 2025: 60/40 milder up to 13 years, all stocks better 15 to 40 years (14 a near tie); 20 years +13% vs -2%; chalk stick-figure Reel, queue/daily/2026-12-17-aa04-worst-case-by-hold, ready. No. 03 small value vs big growth Reel, queued)
- The Mix: 02 (No. 01 bonds vs stocks after inflation; No. 02 U.S. vs international; both in queue/the-mix, not yet scheduled)
- The Long View: 07
- True or False (was Sounds Wrong. It's True.): 08 (Dec 23 idea lab: No. 08 in the 19 U.S. years since 1927 with 5%+ inflation, stocks lost to inflation in 12; held 15 years from the same starts they beat it 17 of 17 (closest 1969 +0.5%/yr); hindsight-free (buy the January after) 12 of 19 and 17 of 17; all 15-year starts 82 of 85; chalk stick-figure Reel, queue/daily/2026-12-23-tf08-stocks-inflation, ready. Dec 16 idea lab: No. 07 since July 1926 tobacco kept pace with tech hardware, $8,907 vs $8,844 real per $1 (9.5% a year each), while tobacco's slice of U.S. market value shrank 3.6% to 0.5% and tech hardware's grew 1.5% to 26.8%; price only $56 vs $886; chalk stick-figure Reel, queue/daily/2026-12-16-tf07-tobacco-vs-tech, ready. Dec 9 idea lab: No. 06 a 60/40 left alone vs reset every year, chalk stick-figure Reel, queue/daily/2026-12-09-tf06-rebalance, ready)
- History Rhymes / News vs. History: 03 (Dec 15 idea lab: No. 03 a 10%+ drop came in 57 of 99 years (1927 to 2025, CRSP all U.S. stocks), 35 still ended up; 20%+ drops ended down 19 of 29; tied to the S&P 500's 11.6% fall Oct 6 to Nov 20, 2026; chalk stick-figure Reel, queue/daily/2026-12-15-nvh03-ten-pct-drops, ready; timely, post before year-end)
- Investor Files / Famous Investors: 03 (Dec 25 idea lab: No. 03 Pia holds Harry Browne's Permanent Portfolio (25% each S&P 500, 10-year Treasuries, T-bills, gold, reset yearly) vs Cole 60/40, real, 1972 to 2025: Pia lost money in 0 of 50 five-year stretches vs Cole's 4 (all starting 1972 to 1977), but Cole beat her in 34 of 35 twenty-year stretches (median $31.6K vs $22.3K per $10K); chalk stick-figure Reel, queue/daily/2026-12-25-fi03-permanent-portfolio, ready. Dec 11 idea lab: No. 02 Buffett 90/10 vs 60/40 in 30-year retirements, chalk stick-figure Reel, queue/daily/2026-12-11-fi02-buffett-90-10, ready)
- Early Retirement (FIRE): 05 (Dec 21 idea lab: No. 05 Flo starts at $50K and cuts 10% after every losing year (never raised back) vs Wes fixed $40K, $1M 60/40, 40 years: Wes ran out 9 of 59, Flo 0, yet Flo spent less in total in all 59 (median $1.19M vs $1.60M; $16K a year by year 40); chalk stick-figure Reel, queue/daily/2026-12-21-fire05-flex, ready. Dec 14 idea lab: No. 04 Vera 1969 vs Hugo 1996, same 5.6% real 30-year return, Vera ran out in year 28, Hugo ended $2.14M; chalk stick-figure Reel, queue/daily/2026-12-14-fire04-same-return, ready. Dec 7 idea lab: Cara 2-year cash cushion vs Nate none, Reel, queue/daily/2026-12-07-fire03-cash-cushion, ready)
- FIRE, Tested: 02 (Dec 11: No. 01 safe withdrawal rate by retirement age; Dec 6: No. 02 Maya 10% vs Jay 50% Reel, published Dec 6 then DELETED by owner: too obvious; exclude from analytics, never repost)

## Data on hand
ENGINE NOTE (Dec 7 idea lab: still true; stubbing build.py/build2.py in /home/claude/v2 with no-op page/render/bag lets omlib import for research and Reels. engine/simple4.py now takes theme=, series= and note= so FIRE and other series can use the 4-beat template. Template-wide: the series label sits ~5px inside the top safe line and 16px notes blur after compression; consider moving the header block down ~20px.) (Dec 6 daily lab): engine/omlib.py imports build3.py, which imports build.py and build2.py; those two files are NOT in the repo, so omlib (and reelkit, which imports plain_series from it) fails on a fresh clone. Workaround in engine/reel_es01.py: stub omlib before importing reelkit. Fix: commit build.py/build2.py or make the import lazy.
LIVE DATA SOURCES (allowed Dec 6; tested from the workspace):
- FRED (fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES): works, no key. (Dec 18: fredgraph.csv returned Access Denied from the shell; alfred.stlouisfed.org/graph/alfredgraph.csv?id=SERIES worked and gives the latest vintage. BLS API v2 hit its unregistered daily limit early in the day.) Rates, mortgage rates (MORTGAGE30US from 1971), CPI, wages, home prices, unemployment.
- Ken French Data Library (mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/*_CSV.zip): works. U.S. size/value since 1926; international and developed markets since 1990.
- Damodaran (pages.stern.nyu.edu/~adamodar): works. Refresh the 1928-present returns each January.
- BLS: use api.bls.gov/publicAPI/v2/timeseries/data/SERIES (works); www.bls.gov blocks scripts (403).
- Treasury (home.treasury.gov), Freddie Mac PMMS (freddiemac.com/pmms), FHFA (fhfa.gov), Federal Reserve DFA (federalreserve.gov), MSCI (msci.com): work.
- Shiller (shillerdata.com): not reachable yet; owner may need to add *.shillerdata.com.
- SEC EDGAR: blocks generic requests; needs a declared contact User-Agent. Don't use the owner's email in it; skip until a project email exists.
Damodaran (NYU Stern) annual returns 1928-2025 for S&P 500, T-bills, 10-yr Treasuries, real estate, gold (in engine/final.py); CPI 1928-2025 (engine/research.py); Pew home price and under-40 income 1975-2024; Freddie Mac annual mortgage rates 1972-2025 (engine/proto_body.py).

## Research ideas not yet used
- Famous Investors / Permanent Portfolio follow-ups (Dec 25, data in queue/daily/2026-12-25-fi03-permanent-portfolio/fi03_data.py, Damodaran histretSP, gold column 7): start in 1972 (gold window closed Aug 1971) and always disclose pre-1972 (lost in 12 of 40 five-year stretches with gold held near $35) and from-1975 results. The retirement version is start-date dependent: from 1972 its worst-case 30-year safe rate (5.3%) beat 60/40 (4.2%, 1973) only because gold jumped 1972 to 1974; from 1975 60/40 wins (6.0% vs 5.3%); never headline it. Damodaran has no long-bond series (Browne used 20 to 30 year Treasuries); 10-year stands in and likely flatters 2022. Ideas: gold's share of the mix's return by decade; 'the year each asset saved the mix' (1974 gold, 2008 bonds, 2022 none); Browne's 15%/35% bands vs yearly reset.
- Asset Allocation / glide path follow-ups (Dec 24, data in queue/daily/2026-12-24-aa05-glide-path/aa05_data.py, Damodaran histretSP retrieved Dec 24): the result is about balance-weighted stock share, not order (steady 64% beat Theo 53 of 59, steady 37% beat Nora only 9), so never present a reverse glide path as a strategy. Ideas: 'what your average stock share hides' as a True or False with a flat-mix comparison; the same savers continuing into 30-year retirements with 4% withdrawals (the phase AA05 did not model: Theo arrives at 80% stocks); 2022 as the year bonds fell as much as stocks after inflation (Nora's only 20%+ loss year was 2022, bonds -22.8% real). Always name the loss episodes (Theo 1974, 2008, 2022) rather than counting overlapping windows alone.
- True or False / inflation follow-ups (Dec 23, data in queue/daily/2026-12-23-tf08-stocks-inflation/tf08_data.py, Ken French factors CRSP 202610 + CPI-U ALFRED Dec 11): the spike-year 1-year result uses hindsight (the year is picked by its own CPI); always show the buy-the-January-after version (12 of 19 at 1 year) and the all-starts base rate (82 of 85 at 15 years, median 7.7%). Ideas: same test for 10-year Treasuries and T-bills in spike years (which asset kept up during the spike?); gold vs stocks in the 1970s spike years (Damodaran gold, don't mix with CRSP in one post); a people version (Ida needs her money in 1 year, Cal in 15, both start Jan 1973).
- SHELVED Dec 23 (explored, not built): 'own the market's biggest industry each January' vs the whole market (Ken French 10/12/30/49 industries, start-of-year market caps, no look-ahead). Over 1927 to 2025 the whole market ended 2.8x to 6.2x ahead in every grouping, but most of the gap is 1927 to 1939 (railroads, utilities): from 1940 the 30-industry version is a near tie (1.07x) and rolling 20-year windows split (market ahead 49 of 80 with 30 industries, 38 of 80 with 49). The robust part is risk (30-industry: 23.8% vs 19.7% yearly swings; worst year 2008 finance -50% vs -44%). Revisit only as a risk story with all groupings shown. Scripts: explore_biggest_industry*.py in the TF08 folder. Side result not to post: buying last year's best industry beat the market by a lot (industry momentum), which would read as a strategy pick.
- Interest Rates follow-ups (Dec 22, data in queue/daily/2026-12-22-ir03-five-pct-yield/ir03_data.py, GS10 and CPI-U via ALFRED): starting yield vs realized real return scatter for all 763 months (any yield beat 10-year inflation 76% of the time; the 1965 to 1968 and 1971 to 1972 starts are the losing clusters); a 3-month T-bill rolling version (does cash keep up with inflation better than a locked 10-year when inflation surprises up?); TIPS history since 1997 (FRED DFII10) vs nominal; 30-year mortgage at 5% vs 8% people story (inflation helps the borrower). Overlapping months cluster in about five episodes: always say so.
- Money at the Movies follow-ups (Dec 18, data in queue/daily/2026-12-18-mm01-back-to-the-future/mm01_data.py, CPI-U via ALFRED): every 30-year start since 1932 to 1989 lost half; 1990 and 1991 kept just over half on yearly averages only (Dec-to-Dec makes 1991 lose half, 63 of 82), so never headline those two. Ideas: a COLA vs no-COLA people version (same $1,000, one raised with CPI); Wall Street (1987) $1,000 to 2025 in stocks; It's a Wonderful Life (Dec 1946) bank-run and deposit-insurance history (needs FDIC failure data); the 1920 price peak as its own True or False. Film titles and years only, no character names or stills.
- Asset Allocation follow-ups (Dec 17, data in queue/daily/2026-12-17-aa04-worst-case-by-hold/aa04_data.py, Damodaran histretSP retrieved Dec 17): the crossover by mix (80/20, 40/60, all bonds: all-bond worst 20 years -37%, worst 30 years -35%); worst vs median by hold as a carousel (median 20-year: 3.88x stocks vs 2.83x 60/40); same test with T-bills instead of 10-year Treasuries; monthly data would move the crossover (Ken French monthly works from the shell); a retiree version is already FI02. Always say the worst windows differ by mix and are U.S.-only.
- Industry follow-ups (Dec 16, data in queue/daily/2026-12-16-tf07-tobacco-vs-tech/tf07_data.py, Ken French 30 industries with and without dividends, CRSP 202610): the near-tie is end-date sensitive (Sep 2026 tech hardware ~21% ahead; tobacco 4.4x ahead in Jun 2016; monthly lead swapped 41 times), so always show the spread. Ideas: the biggest industry of 1926 (transportation incl. railroads, 18.7% of market value, now 1.5%) returned 8.4% nominal vs the market's 10.3%; coal worst of 30 (6.3% nominal); 'dividends share of each industry's return' bar race (owner's favorite format); 49-industry file (49_Industry_Portfolios) for software and semiconductors separately (check start dates). Software (SIC 7370-7372) sits in Servs in the 30-industry file. Never imply an industry to buy.
- News vs. History follow-ups (Dec 15, data in queue/daily/2026-12-15-nvh03-ten-pct-drops/nvh_data.py, Ken French daily CRSP 1926 to Oct 2026): counts are threshold-sensitive (1949 9.93%, 1997 9.92%, 2016 10.05% without the prior close, 2001 30.01%), so always show several thresholds; the 10% to 15% bucket ended up in 19 of 19 years but that bucket is cherry-picked, don't headline it. Ideas: a people version (Sid sells at the first 10% drop and holds T-bills to year end vs Hal holds: Hal ahead in 32 of 57 years, a weak contrast, skip unless rebuilt over longer horizons); years with no 5% drop (only 6: 1954, 1958, 1961, 1964, 1995, 2017).
- Famous Investors follow-ups (Dec 11, data in queue/daily/2026-12-11-fi02-buffett-90-10/fi02_data.py): horizon version (90/10 vs 60/40 run-outs by horizon 20 to 40 years: the 60/40 ran out as often or less up to 26 years, Buffett's mix never more often from 28 to 40; a crossover chart); 90/10 vs 100% stocks (100% ran out 5 times at 4% over 30 years vs 3: the 10% T-bills helped); Graham's 25% to 75% stock band rule from The Intelligent Investor tested; Bogle's age-in-bonds rule vs 90/10. Each needs the source quote retrieved that run.
- Rebalancing follow-ups (Dec 9, data in queue/daily/2026-12-09-tf06-rebalance/tf06_data.py): people version (Rae resets her 60/40 yearly, Ned never does; at 30 years Ned ended ahead in 56 of 69 but held a median 86% stocks); retiree version (drift during withdrawals); rebalancing bands vs yearly. Median end-wealth ratio left alone / reset: 0.99 at 20y, 1.07 at 30y, 1.25 at 40y.
- Interest Rates follow-ups (Dec 8, data in queue/daily/2026-12-08-ir02-fed-hike-cycles/ir02_data.py): people version (Hal holds stocks vs Cal moves to T-bills at every first hike: $125K vs $42K real, Feb 1994 to Oct 2026); 10-year Treasury at 5%: what bonds bought at 5%+ yields did (history only, careful with forecast framing); stocks after the Fed's first CUT. Data: Ken French monthly via mba.tuck.dartmouth.edu works from the shell (F-F_Research_Data_Factors through Oct 2026).
- FIRE 1 (computed by engine/fire_research.py, 100% stocks, real returns, FI = 25x annual spending, income and spending fixed in real terms, no taxes or fees): years to financial independence by savings rate, across the 48 start years 1928-1975: save 10% -> median 40 (31-46); 25% -> 25 (18-34); 50% -> 15 (9-23); 70% -> 8 (6-13). Great story post with two coin characters (one saves 10%, one 50%) and a Reel.
- FIRE 2: the 4% rule with 60/40, real returns: lasted 30 years in 65 of 69 starts, 40 years in 50 of 59, but 50 years (an early retiree's horizon) in only 37 of 49. 3.5% lasted 50 years in 45 of 49; 3% in 49 of 49. Recompute before use.
- FIRE backtest grid (engine/fire_research.py grid(): fixed inflation-adjusted withdrawals, annual rebalancing, S&P 500 + 10-yr Treasuries, no fees or taxes). Recompute before use. Headlines it supports:
  * All-bond retirements fail worst: over 50 years, 4% never lasted (0 of 49 starts); worst-case safe rate 1.4% (1941 start, inflation).
  * About 75% stocks gave the highest worst-case safe rate at every horizon: 3.8% (30y), 3.6% (40y), 3.4% (50y). 100% stocks was slightly lower in the worst case (1929 start).
  * The 4% rule is near the worst case, not the typical case: the median 30-year retiree with 60/40 could have spent about 6.5%; the median 50-year retiree about 4.6%.
  * The worst year to retire with a balanced portfolio was 1966 (inflation in the 1970s), not 1929.
  Always show the assumptions on the image. Never present a rate as safe for the viewer; it's what history did.
- 4% rule with 60/40 real returns: failed only for 1965, 1966, 1968, 1969 starts.
- Bonds beat stocks in 13 of 89 ten-year windows but 1 of 79 twenty-year windows (1929 start).
- Your start date picks the winner: since 2000 gold 15x vs stocks 7.4x; since 1980 stocks 192x vs gold 8.5x.
- Real stock returns by decade: 1950s +16.9%/yr, 1970s -1.4%, 2000s -3.4%, 2010s +11.5%.
- Lump sum beat a 5-year phase-in in 64 of 89 ten-year windows.
- March 2026: gasoline CPI +21.2% in one month, the largest since the series began in 1967 (BLS). History Rhymes vs the 1970s oil shocks.
- Prices in hours of work (Model T, 1950s house, college): need a solid source first.
- Money at the Movies series (titles and real data only, no stills): Wall Street 1987 ($1,000 that year became about $63k by 2025), Mary Poppins 1964, Back to the Future 1985 to 2015, The Big Short.
- From the Content thread (Dec 6, ideas only; each needs real data and all 6 QC rounds before use):
  * Steady monthly investing: $500 a month in the S&P 500 over every 40-year window since 1928 (Damodaran), worst, median and best ending values after inflation vs the $240k put in. Check it doesn't repeat FIRE No. 02.
  * Famous Investors / Market History: family fortunes that faded (Vanderbilt, d. 1877) vs those that lasted. Only with a sourced number per claim; the "no millionaires at the 1973 reunion" line is a family anecdote (Fortune's Children, 1989), so label it as such or skip it.
  * Cost per wear vs price, only if built from a published data source (e.g. BLS CPI apparel vs durable goods), never invented prices.

## Week of Dec 6 (set up Dec 5)
Dec 6 update 4 (owner approved): Mon Dec 7 7pm = Prices vs pay since 2000 Reel (reels/2026-12-07_P2000_v2.mp4), replacing the 50/50 quiz; Wed Dec 9 9am = Interest Rates No. 01 carousel (posts/2026-12-09-ir01), replacing the housing post. Quiz (W1B) and housing (W1D) are backups. Week: 6 Reels, 2 carousels.
Dec 6 update 3: Sun Dec 13 6pm is now the best-years story as a Reel (reels/2026-12-13_H_bestyears.mp4), making this week 5 Reels of 8 posts. The W1H carousel is a backup.
Dec 6 update 2: Thu Dec 10 11am is now the U.S. vs international Reel (reels/2026-12-10_X_intl_v3.mp4), replacing the 1929 Reel, which overlapped Monday's quiz slide 3. The 1929 Reel (reels/2026-12-week1d_E_1929.mp4) is a backup for a later week.
Dec 6 update: Dec 11 2pm slot is now FIRE, Tested No. 01 (posts/2026-12-11-fire01), replacing the cash-after-inflation carousel W1F, which overlapped Saturday's cash Reel. W1F is a backup; don't reuse it within a week of a cash-vs-inflation post.
Reels went out Dec 6, 8, 10, 12 (Buffett, every year, 1929, cash vs inflation); carousels Dec 7, 9, 11, 13. The carousel versions of the four Reel stories (posts/2026-12-06-v4/W1A, W1C, W1E, W1G) are unused backups; reuse them only weeks later and fix W1E first: its slides say "1928 high", which must become "end-1928 level" with the note that the Sept 1929 peak was higher. Daily post checks run 20 minutes after each slot; if a post fails, the backup goes out and the owner is told.

## Growth loop (every Sunday)
1. Measure last week from Buffer metrics: reach, likes, saves, shares, comments, follower change; newsletter signups if beehiiv is connected. Saves and shares weigh most.
2. Compare with the experiment log below. Keep what wins.
3. Plan the week: about 70% proven formats, about 30% clearly labeled experiments (one variable at a time).
4. Produce, run QC, schedule every QC-passed post in Buffer, report (no approval step since Dec 6).
5. Append results and lessons here.

## Experiment log
- ENDED (Dec 6, owner feedback: the 1.5s hook card was 'too short or unnecessary'): no static hook cards. Instead every Reel must MOVE from the first frame: title on screen, bars/lines already animating, counters ticking. Cover frame = a late frame showing the result (thumbnailOffset ~11000). Original test note: HOOK-FIRST REELS. reelkit.make_hook shows the punchline numbers in their colors for the first 1.5s, then the story plays. Test: Thu Dec 10 (U.S. vs intl) and Sun Dec 13 (best years) WITH the hook; Tue Dec 8 (average year) and Sat Dec 12 (cash) WITHOUT. Cover frame = the hook (thumbnailOffset ~700ms). Compare reach, views and (saves+shares)/1k reach; ask the owner for each Reel's retention graph (3-second hold rate). If hooks win, make them the default for every Reel.
| Week | Test | Result | Keep? |
|---|---|---|---|
| Dec 5 | Newton bubble, icon style, posted manually | pending | |
| Dec 6-12 | Dark chart style, single images (Buffett, 50/50 quiz, every year, housing, 1929, asset classes, safe streaks) | pending | |
| Dec 13 | First carousel (10 best years, 4 slides) | pending | |
| Dec 6 (daily lab) | First metrics: Buffett Reel reached 109 people with 9.5s average watch of 15s (63%), 1 share; the Newton icon image reached 0. Too few posts to call a winner. Early read: a timely news hook (Buffett's death) plus a Reel got non-follower reach; a static image got none. Keep Reels as the default, keep news-tied hooks. | early | yes |
| Dec 7 (daily lab) | Metrics for 8 Reels (Dec 6 to 7): reach 58 to 124, saves 0 and shares 0 on every post except Buffett (1 share). Avg watch: 34s comparison Reels 5.7 to 6.9s (17 to 20%), 55s instant-hook Reel 3.0s, 41s word-reveal Reel 6.4s, 13.3s Chase cut 4.0s (30%, only ~6h of data). Best reach: Bonnie bonds vs 1929 (124), a 'safe asset lost' myth. No save/share signal yet, so no new reuse items; keep payoff-first short cuts and 'safe choice backfired' myths, and push a concrete 'Save this' line to test saves. | early | yes |
| Dec 8 (daily lab) | 15s single-chart Reel (every year, Dec 8 9am) got the best watch share yet: 6.91s of 15s (46%) and reach 116 in ~6h, vs 14s people-comparison cuts at 3.85s (29%, Chase) and 5.16s (37%, Dana, reach 58). Saves and shares still 0 on every post but Buffett. Today's build follows it: a 16s single chart with the payoff number on frame 1, tied to the Fed decision week, plus a 'Save this for the next time rates make headlines' line to test saves. | early | yes |
| Dec 9 (daily lab) | Dark chalk stick-figure ERAS Reel: best avg watch since Buffett (8.24s) and reach 113 in ~6h; its light twin got 48 reach and 5.81s; MORT15 (text-heavy rate chart at 9:00am, minutes after the two ERAS posts) got 21 reach and 1.77s. Saves and shares still 0 on every post but Buffett. Three Reels within 11 minutes split the morning; ops should space posts. Today's build uses the chalk style with a 'Save this' line. | early | yes |
| Dec 11 (daily lab) | Reach is stuck at about 105 to 115 on every Reel since Dec 8 (except MORT15, 45), and saves and shares are still 0 on everything but the Buffett Reel (9.1 per 1k, still the only top-20% post; reuse item already queued). Stick vs no-stick so far: Dec 10 stick 6.62s avg watch vs no-stick 5.99s; Dec 11 stick 6.75s; Dec 9 no-stick T-bills 6.37s. Stick figure leads slightly on watch time, not on reach. Best watch times are a famous name (Buffett 9.6s) and the ERAS chalk (8.2s), so today's Friday build pairs both: a Buffett chalk stick-figure Reel. | early | yes |
| Dec 12 (daily lab) | Stick figure now ahead on avg watch in every pairing: TF06 7.65s (Dec 12 9am, best non-Buffett since ERAS), SWR 6.91s, INTL 6.62s vs no-stick Sam vs Tim 5.95s, T-bills 6.37s and the prices-vs-pay bar race 3.83s (Dec 11 6pm, the owner's favorite format, worst watch this week). Reach is still flat at 105 to 113 and saves/shares are still 0 everywhere except Buffett, so no new reuse items. Today's build keeps the chalk stick-figure style, payoff in the headline, and tests a non-market topic (life expectancy) with a direct retirement-money question in the caption. | early | yes |
| Dec 13 (daily lab) | Best no-stick Reel yet: the 1929 vs 1973 vs 2000 crash-recovery myth (7.32s avg watch, reach 106), a "the famous crash wasn't the worst" myth-bust in the hook. Worst: IR02 Fed hiking cycles (4.46s, reach 103 in ~6h): a question hook plus a dense single chart. Stick figure still leads on avg watch (TF06 7.75s). Saves and shares still 0 on every post but Buffett, so no new reuse items. Today's build: myth-bust hook (a famous recession alarm was late) in the chalk stick-figure style. | early | yes |
| Dec 14 (daily lab) | Best avg watch of the week outside Buffett: PEAK00 "bought at the 2000 top still beat safe" stick Reel, 7.92s (reach 76 after ~6h, views 142, 1 like). Worst: IR02 Fed hiking cycles, 4.42s (question hook, dense chart). Best-years stick re-run: 6.62s, reach 115. Saves and shares still 0 on every post except Buffett (9.1/1k), so no new reuse items. "Even the worst case beat the safe choice" myth hooks keep winning on watch time; today's build uses a same-number, opposite-outcome hook (FIRE04) with a "Save this" line to keep testing saves. | early | yes |
| Dec 15 (daily lab) | Best: PEAK00 "bought at the 2000 top still beat safe" stick Reel climbed to 8.09s avg watch and reach 121 (best non-Buffett watch time to date). Worst: ES01 consumer-mood re-cut, reach 40 and 3.76s, which backs the Dec 15 Analytics call to drop economy-signal topics; IR02 (rates, 4.42s) is the other weak one. HOLD (1-year vs 20-year holds, stick) 6.82s, reach 110. Saves/shares still 0 except Buffett (9.1/1k, reuse already queued). Today's Tuesday build skips macro and rates: a News vs. History market-drop myth (a 10% fall came in most years) in the chalk stick style, tied to this fall's 11.6% S&P drop. | early | yes |
| Dec 16 (daily lab) | Best: RET66 (Ed 1966 vs Lou, crash start beat high start, stick, send-prompt ending) 8.57s avg watch, reach 112 in ~6h, the best non-Buffett watch time so far; two named retirees with opposite outcomes keep winning (FIRE04-style). Worst: ES01 re-cut (3.67s, reach 42); weakest new one GOLD decades (stick, 5.46s, reach 103), a decade-table chart like INTL. Saves/shares still 0 on all posts except Buffett (9.1/1k, reuse queued), no new reuse items. Today's build: a 'the obvious winner didn't win' myth (tobacco kept pace with tech hardware since 1926) in the chalk stick style with the send-prompt ending. | early | yes |
| Dec 17 (daily lab) | Best: RET66 (8.63s, reach 113) and the new FLAT eras Reel ('went nowhere for 16 years, then 15% a year for 18', stick, 7.94s, reach 124 in ~6h, best reach since Bonnie on Dec 6). Worst new: DIVS ($21 price-only vs $706 with dividends, stick, 4.65s, reach 101): a two-number definition story with no characters or turn, like GOLD and the prices bar race. Saves/shares still 0 except Buffett (9.1/1k), no new reuse items. Today's build: two named investors with opposite outcomes plus a myth hook (the 'safe' 60/40 had the worse worst case over 15+ year holds), chalk stick style, send ending. | early | yes |
| Dec 18 (daily lab) | New: SAFE ('safe' 20/80 retirement ran out 26 times vs 4 for 60/40, stick) 7.31s, reach 105 in ~6h, and BONDS decades (stick) 6.63s, reach 116. Best still RET66 (8.63s) and FLAT (7.94s, reach 124); worst DIVS (4.65s). Decade-table Reels (GOLD 5.46s, BONDS 6.63s) keep trailing two-person stories. Saves/shares still 0 on every post except Buffett (9.1/1k), no new reuse items. Today's build: first Money at the Movies (Back to the Future's two 30-year jumps, two named pensioners, 'lost over half on both' payoff in the red headline line), chalk stick style, send ending. | early | yes |
| Dec 19 (daily lab) | New: TWENTY (best vs worst 20-year start, 1980 $119K vs 1929 $11K, stick) reach 132 in ~6h, the best reach of any post so far, 7.30s avg watch; Sam vs Cal after 2008 (stick) 5.44s, reach 119, the weakest new one: a 'stayed vs went to cash' contrast most viewers can predict. Best watch still RET66 (8.63s), FLAT (7.89s). Saves/shares still 0 on every post except Buffett (9.1/1k), no new reuse items. Two-number best-vs-worst hooks with a dollar payoff lead on reach; predictable winners trail on watch time. Today's build: a non-obvious two-person decision (Social Security at 62 vs 70) with the surprising base rate (most 62-year-olds live past the break-even) in the caption hook. | early | yes |
| Dec 20 (daily lab) | New: FI02 Buffett re-cut (dollar hook, stick) 5.56s, reach 114; FIRE03 Cara cash-cushion re-cut 6.52s, reach 105 (~8h). TWENTY settled at reach 133, the best reach so far. Re-cuts of older stories trail new two-person stories on watch time (RET66 8.63s, FLAT 7.89s). Saves/shares still 0 on every post except Buffett (9.1/1k), no new reuse items. Today's build: Economic Signals as a three-person market-timing story with dollar bars (Ivy/Hal/Jo, yield curve), not a pure indicator chart, since pure macro Reels (ES01) had the worst reach. | early | yes |
| Dec 21 (daily lab) | First save on any post: PT02 Ray live-to-90 (stick, 'planned to 76, 1 in 4 live to 90' hook) 1 save, reach 119 in ~8h, 8.4/1k, though only 5.63s avg watch; a 'how long must money last' fact with a personal age may be the most save-worthy topic so far. Reuse item queued (carousel). Goldie gold-1980 stick re-run 6.84s, reach 115. Watch-time leaders unchanged (RET66 8.63s, FLAT 7.89s). Today's build: FIRE No. 05 two-retiree spending-rule story (Flo vs Wes) with a usable horizon/longevity angle, chalk stick style. | early | yes |
| Dec 22 (daily lab) | New best non-Buffett watch time: the 4% vs 5% run-out Reel ('Spend 4%... ran out 4 times. Spend 5%... 19 times', stick, Dec 21 6pm) 9.08s avg watch, reach 110 (~23h): a two-number base-rate hook on a decision the viewer faces (how much to spend). Rita 'safe' T-bill retirement re-run 6.13s (~6h); re-runs keep trailing new stories. Saves/shares still 0 except Buffett (9.1/1k) and PT02 (8.4/1k), no new reuse items. Today's build: same-number, opposite-outcome people story (FIRE04 style) tied to the news (10-year at 5.02%, Fed hike Dec 9): Ned and Lou both locked in 5.28%, only Lou beat inflation, with the full 88-month base rate on screen. | early | yes |
| Dec 23 (daily lab) | New: FIRE04 Vera vs Hugo (same 5.6% return, opposite outcomes, stick, 9am) 6.63s avg watch, reach 109 in ~6h; INFL Gus $100-in-a-drawer named stick 6.01s, reach 108. Leaders unchanged: 4% vs 5% run-out (9.01s), RET66 (8.63s). Reach sits at 105 to 133 on every Reel for two weeks; saves/shares still 0 except Buffett (9.1/1k) and PT02 (8.4/1k), no new reuse items. Two-number base-rate hooks on a decision (how much to spend, how long to hold) lead watch time. Today's build: a True or False base-rate flip (stocks lost to inflation in 12 of 19 spike years, beat it 17 of 17 over 15 years), stick style, no people, to test a non-retirement topic. | early | yes |
| Dec 24 (daily lab) | New: Lia lump sum vs Sam monthly (stick, 'came out ahead 70% of the time' base-rate hook) 7.13s avg watch, reach 111 (~23h), the best new Reel since FIRE04; PT01 Ed workers-per-retiree named re-cut 6.53s, reach 110 (~6h). Leaders unchanged (4% vs 5% run-out 9.01s, RET66 8.63s). Saves/shares still 0 except Buffett (9.1/1k) and PT02 (8.4/1k); no new reuse items. A two-person decision with a percent-of-the-time base rate keeps beating re-cuts. Today's build: Asset Allocation No. 05, Nora (80% to 20% stocks while saving) vs Theo (reverse), stick style, with the honest twist on screen (balance-weighted 37% vs 64% stocks: the money in stocks, not the order, drove it) and the loss-risk trade-off. | early | yes |
| Dec 25 (daily lab) | New: Nell NVH03 named stick re-cut (Dec 25 9am) 6.53s avg watch, reach 112 (~7h); Kai 'after a 20% year the next rose 20 of 27' (stick, Dec 24 6pm) 5.23s, reach 105, the weakest new Reel this week: a one-person 'what came next' base rate with a predictable-sounding answer. Leaders unchanged (4% vs 5% run-out 9.01s, RET66 8.63s); Lia lump sum settled at 7.13s. Saves/shares still 0 except Buffett (9.1/1k) and PT02 (8.4/1k); no new reuse items. Today's build: Famous Investors No. 03, two people and a famous name (Buffett-style hook) with a trade-off on screen: Browne's Permanent Portfolio never lost over 5 years since 1972, a 60/40 beat it over 20 years 34 of 35. | early | yes |
| next | First Reel (10 best years animation, reels/2026-12_bestyears.mp4) already sits in Buffer as an undated draft, post id 6b14cad1917a597feb7eb4dc; Buffer accepted the MP4 (Dec 5 test). Give it a date at least a week after the Dec 13 carousel (Dec 20 or later) in a plan the owner approves; don't create a duplicate | pending | |

## Performance by series and time slot
(fill in from metrics; times ET; s+s/1k = (saves+shares) per 1,000 reach)
| Date | Format | Series | Hook (first caption line) | Time | Reach | Views | Likes | Comments | Saves | Shares | Follows | s+s/1k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dec 5 | Single image | Market History | Even the man who explained gravity couldn't escape it. | 4:19pm | 0 | 0 | 1 | 0 | 0 | 0 | 0 | n/a |
| Dec 6 | Reel | Famous Investors | Warren Buffett, 1930 to 2026. | 7:17am | 110 | 123 | 1 | 0 | 0 | 1 | n/a | 9.1 |
| Dec 6 | Reel | Market History | Four years in Treasury bills cost Pat $620K. | 4:49pm | 111 | 118 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 6 | Reel | Market History | Bonnie's "safe" bonds lost as much as the 1929 crash... | 4:43pm | 124 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 6 | Reel | Market History | Gold beat the S&P 500 2 to 1 since 2000. | 4:37pm | 112 | 118 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 6 | Reel | Market History | The worst market timer in history still ended with almost 4x... (34s) | 4:31pm | 102 | 108 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 6 | Reel | Market History | The worst investor in history still won. (word reveal, 41s, avg watch 6.4s) | 6:13pm | 70 | 78 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 6 | Reel | Market History | He only bought at record highs. He still won. (instant hook, 55s, avg watch 3.0s) | 6:20pm | 70 | 77 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 7 | Reel | Market History | He only bought after great years. It cost him $986K. (13.3s, avg watch 4.0s, metrics ~6h old) | 9:04am | 58 | 69 | 0 | 1 | 0 | 0 | n/a | 0.0 |
| Dec 7 | Reel | Market History | (update Dec 8) Chase cut, 13.3s: reach now 73, views 86, avg watch 3.85s (29%) | 9:04am | 73 | 86 | 0 | 1 | 0 | 0 | n/a | 0.0 |
| Dec 7 | Reel | Market History | Waiting for the dip cost Dana $183K. (word reveal, 14s, avg watch 5.16s) | 6:04pm | 58 | 66 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 8 | Reel | Market History | Stocks' average year since 1928: about +12%. (15s single chart, avg watch 6.91s = 46%, ~6h of data) | 9:06am | 116 | 139 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 7 | Reel | Market History | (update Dec 9) Dana, 14s word reveal: reach 65, views 72, avg watch 4.84s | 6:04pm | 65 | 72 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 8 | Reel | Market History | (update Dec 9) Every year, 15s: reach 116, views 139, avg watch 6.81s (45%) | 9:00am | 116 | 139 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 8 | Reel | Early Retirement (FIRE) | Stan retired in 2000 with $1M, all in stocks. He's down to $55K. (D5, avg watch 7.38s) | 6:00pm | 105 | 137 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Market History | Three of the S&P 500's six big eras paid 2.4% a year or less after inflation. (ERAS6 light cartoon, avg watch 5.81s, ~6h) | 8:49am | 48 | 58 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Market History | Half of the last 98 years, the S&P 500 barely beat inflation (ERAS dark chalk stick figure, avg watch 8.24s, ~6h) | 8:51am | 113 | 145 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Interest Rates | Today's 7.21% mortgage rate is the exact median since 1971... (MORT15, avg watch 1.77s, ~6h) | 9:00am | 21 | 21 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Market History | (update Dec 11) ERAS dark chalk: reach 114, views 146, avg watch 8.17s | 8:54am | 114 | 146 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Interest Rates | (update Dec 11) MORT15: reach 45, views 49, avg watch 3.76s | 9:04am | 45 | 49 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 9 | Reel | Market History | $10,000 in "safe" T-bills for 98 years grew to just $13,701 after inflation. (no stick, avg watch 6.37s) | 6:04pm | 108 | 134 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 10 | Reel | Market History | International stocks beat the U.S. in 3 of the last 6 decades. (stick figure, avg watch 6.62s) | 9:08am | 106 | 127 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 10 | Reel | Market History | Sam started investing right before the 1929 crash. He still beat the guy who waited... (no stick, avg watch 5.99s) | 6:06pm | 111 | 136 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 11 | Reel | Early Retirement (FIRE) | Retire before 50 and the 4% rule ran out of money about 1 in 5 times. (stick figure, avg watch 6.75s, ~8h of data) | 9:07am | 109 | 129 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 11 | Reel | Early Retirement (FIRE) | (update Dec 12) SWR stick: reach 109, views 129, avg watch 6.91s | 9:07am | 109 | 129 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 11 | Reel | Market History | Since 2000, pay rose 139%. Hospital services rose 314%. TVs fell 98%. (prices vs pay bar race, no stick, avg watch 3.83s) | 6:06pm | 105 | 114 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 12 | Reel | True or False | Leave a 60/40 mix alone for 20 years and it beat yearly rebalancing in only 38 of 79 periods. (TF06 stick, avg watch 7.65s, ~6h) | 9:06am | 113 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 10 | Reel | Market History | (update Dec 12) Sam vs Tim 1929, no stick: reach 111, views 136, avg watch 5.95s | 6:06pm | 111 | 136 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 12 | Reel | Market History | The 1929 crash recovered faster than the crashes of 1973 and 2000. (no stick, avg watch 7.32s, ~19h) | 6:04pm | 106 | 138 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 12 | Reel | True or False | (update Dec 13) TF06 stick: reach 113, views 132, avg watch 7.75s | 9:06am | 113 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 13 | Reel | Interest Rates | Rate hikes are bad for stocks, right? Not in 5 of the last 6 completed hiking cycles. (IR02 no stick, avg watch 4.46s, ~6h) | 9:07am | 103 | 112 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 13 | Reel | Interest Rates | (update Dec 14) IR02 no stick: reach 104, views 113, avg watch 4.42s | 9:07am | 104 | 113 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 13 | Reel | Market History | $1 in stocks in 1928 grew to $11,576. Miss just the 10 best years out of 98, and it's $370. (best years, stick, avg watch 6.62s) | 7:05pm | 115 | 135 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 14 | Reel | Market History | Buying stocks at the very top in 2000 still beat playing it safe by 4.5x. (stick, avg watch 7.92s, ~6h of data) | 9:09am | 76 | 142 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 14 | Reel | Market History | (update Dec 15) PEAK00 stick: reach 121, views 152, 1 like, avg watch 8.09s | 9:09am | 121 | 152 | 1 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 14 | Reel | Economic Signals | Consumer mood hit its low after the recession had already started, in all 6 U.S. recessions since 1978. (ES01 re-cut, no stick, avg watch 3.76s) | 6:08pm | 40 | 47 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 15 | Reel | Market History | Hold U.S. stocks for 1 year and you lost money after inflation 32% of the time. Hold for 20 years: 0 of 79 times. (HOLD stick, avg watch 6.82s, ~6h) | 9:08am | 110 | 124 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 15 | Reel | Market History | Gold beat stocks in 3 of the last 6 decades. (GOLD stick, avg watch 5.46s, ~19h) | 6:07pm | 103 | 115 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 15 | Reel | Market History | (update Dec 16) HOLD stick: reach 110, views 124, avg watch 6.77s | 9:08am | 110 | 124 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 14 | Reel | Economic Signals | (update Dec 16) ES01 re-cut: reach 42, views 49, avg watch 3.67s | 6:08pm | 42 | 49 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 16 | Reel | Early Retirement (FIRE) | The retiree who started in the middle of a crash ended with $1.25M. The one who started near a market high ran out. (RET66 stick, send prompt, avg watch 8.57s, ~6h) | 9:10am | 112 | 141 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 16 | Reel | Early Retirement (FIRE) | (update Dec 17) RET66 stick: reach 113, views 143, avg watch 8.63s | 9:10am | 113 | 143 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 16 | Reel | Market History | $1 in stocks in 1928 is worth $21 today from price gains alone. With dividends reinvested, it's $706. (DIVS stick, avg watch 4.65s, ~22h) | 6:08pm | 101 | 107 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 17 | Reel | Market History | Stocks went nowhere for 16 years. Then they made 15% a year for 18. (FLAT stick, avg watch 7.94s, ~6h) | 9:10am | 124 | 150 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 17 | Reel | Market History | "Safe" bonds lost to inflation in 5 of the last 10 decades. (BONDS stick, avg watch 6.63s, ~23h) | 6:05pm | 116 | 131 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 18 | Reel | Early Retirement (FIRE) | The "safe" retirement ran out of money 26 times. The 60/40 one ran out 4 times. (SAFE stick, avg watch 7.31s, ~6h) | 9:11am | 105 | 130 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 18 | Reel | Early Retirement (FIRE) | (update Dec 19) SAFE stick: reach 106, views 131, avg watch 7.26s | 9:11am | 106 | 131 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 18 | Reel | Market History | Sam put $10K in stocks after the 2008 crash and stayed: $66.5K after inflation. Cal moved his $10K to cash: $8.1K. (stick, avg watch 5.44s, ~19h) | 6:07pm | 119 | 134 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 19 | Reel | Market History | $10K in stocks for 20 years: started in 1980, it grew to $119K. Started in 1929, it was $11K. (TWENTY stick, avg watch 7.30s, ~6h) | 9:09am | 132 | 161 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 17 | Reel | Market History | (update Dec 19) FLAT stick: reach 125, views 151, avg watch 7.89s | 9:10am | 125 | 151 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 19 | Reel | Market History | (update Dec 20) TWENTY stick: reach 133, views 162, avg watch 7.21s | 9:09am | 133 | 162 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 19 | Reel | Famous Investors | Buffett's 90% stocks plan for his wife left a typical $3.2M after 30 years of retirement. A 60/40 left $1.4M. (FI02 re-cut, stick, avg watch 5.56s, ~19h) | 6:06pm | 114 | 128 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 20 | Reel | Early Retirement (FIRE) | Cara kept 2 years of spending in cash and ended with less: a typical $1.02M vs Nate's $1.39M. (FIRE03 re-cut, stick, avg watch 6.52s, ~8h) | 9:09am | 105 | 121 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 21 | Reel | Early Retirement (FIRE) | Spend 4% a year in retirement and the money ran out 4 times. Spend 5% and it ran out 19 times. (stick, avg watch 9.08s, ~23h; best non-Buffett watch time ever) | 6:08pm | 110 | 144 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 22 | Reel | Early Retirement (FIRE) | Rita's "safe" retirement ran out of money in 2000. (stick re-run, avg watch 6.13s, ~6h) | 9:12am | 112 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 21 | Reel | Population Trends | (update Dec 22) PT02 Ray live-to-90: unchanged, reach 119, views 146, 1 save, avg watch 5.63s | 9:12am | 119 | 146 | 0 | 0 | 1 | 0 | n/a | 8.4 |
| Dec 20 | Reel | Market History | Goldie bought gold in 1980 and waited 31 years to get her money back. (stick re-run, avg watch 6.84s, ~23h) | 6:07pm | 115 | 139 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 21 | Reel | Population Trends | Ray, 65, planned his money to last to 76. About 1 in 4 men his age live to 90. (PT02 stick, avg watch 5.63s, ~8h; FIRST SAVE on any post) | 9:12am | 119 | 146 | 0 | 0 | 1 | 0 | n/a | 8.4 |
| Dec 20 | Reel | Early Retirement (FIRE) | (update Dec 21) FIRE03 re-cut: reach 105, views 121, avg watch 6.47s | 9:09am | 105 | 121 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 23 | Reel | Early Retirement (FIRE) | Vera and Hugo both earned 5.6% a year over 30 years of retirement. Vera ran out of money. Hugo ended with $2.1M. (FIRE04 stick, avg watch 6.63s, ~6h) | 9:00am | 109 | 133 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 22 | Reel | Market History | Gus put $100 in a drawer in 1970. At 2025 prices it buys only $11.57 worth of stuff. (INFL named stick, avg watch 6.01s, ~23h) | 6:00pm | 108 | 121 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 22 | Reel | Early Retirement (FIRE) | (update Dec 23) Rita stick re-run: reach 112, views 132, avg watch 6.09s | 9:00am | 112 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 21 | Reel | Early Retirement (FIRE) | (update Dec 23) 4% vs 5% run-out: reach 110, views 144, avg watch 9.01s | 6:00pm | 110 | 144 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 23 | Reel | Market History | Lia invested her $12K all at once. Sam put in $1K a month for a year. Lia came out ahead 70% of the time. (stick, avg watch 7.13s, ~23h) | 6:00pm | 111 | 137 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 24 | Reel | Population Trends | When Ed retired in 1960, 5.1 workers paid Social Security tax for each person on benefits. For his grandson retiring in 2025, it was 2.6. (PT01 named stick re-cut, avg watch 6.53s, ~6h) | 9:00am | 110 | 130 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 23 | Reel | Early Retirement (FIRE) | (update Dec 24) FIRE04 Vera vs Hugo: unchanged, reach 109, views 133, avg watch 6.63s | 9:00am | 109 | 133 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 22 | Reel | Market History | (update Dec 24) INFL Gus: unchanged, reach 108, views 121, avg watch 6.01s | 6:00pm | 108 | 121 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 22 | Reel | Early Retirement (FIRE) | (update Dec 24) Rita re-run: reach 113, views 132, avg watch 6.09s | 9:00am | 113 | 132 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 24 | Reel | Market History | Kai bought stocks right after a year when they jumped 20% or more. The next year rose too, 20 of 27 times. (stick, avg watch 5.23s, ~23h) | 6:00pm | 105 | 118 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 25 | Reel | News vs. History | Nell's stocks dropped 10% partway through the year. In U.S. market history, years like that still ended higher 35 of 57 times. (NVH03 named stick re-cut, avg watch 6.53s, ~7h) | 9:00am | 112 | 133 | 0 | 0 | 0 | 0 | n/a | 0.0 |
| Dec 24 | Reel | Population Trends | (update Dec 25) PT01 Ed re-cut: reach 111, views 131, avg watch 6.47s | 9:00am | 111 | 131 | 0 | 0 | 0 | 0 | n/a | 0.0 |
Dec 7 idea lab: Buffer still returns no metrics for the posts shared with shareNow and no tags (Buffett 7:00am copy, FM02, STOP01 v1 and v2); every tagged post has metrics. Earlier note: Not yet measured (Buffer had no metrics at the Dec 6 evening run; posts under ~24h old): Buffett 7:00am copy (6b1478b0, metrics null), FM02 (deleted, excluded), STOP01 v1 and v2, S1 Bea vs Carl, S2 Goldie vs Stan, S3 Bonnie vs Stan, S4 Pat vs Fran. Review them in the Dec 7 run.

## Error log
| Date | Post | Error | Caught in |
|---|---|---|---|
| Dec 5 | Housing caption | Said ratio is above the 2006 peak (3.5 vs 3.6) | Claim audit |
| Dec 5 | Best years caption | Called 1953 (-1%) a terrible year | Claim audit |
| Dec 5 | Best years carousel slide 3 | 1928 paired with 2025's return (index wraparound) | Data recheck |
| Dec 5 | Average-year post | Duplicated the every-year post with a different count (7 vs 6) | Consistency |
| Dec 5 | Buffett chart and caption | S&P comparison typed as $462k; data says $455k | Data recheck |
| Dec 5 | Buffett slide 3 | "Losing years were mostly small": only 8 of 21 within 10 points | Claim audit |
| Dec 5 | 1929 chart | Dot-com drop labeled -38%; data says -37.4% (hardcoded label) | Data recheck |
| Dec 5 | 50/50 slide 3 | Gain needed typed as 186%; data says 184% | Data recheck |
| Dec 5 | 50/50 quiz | "Sounds Wrong. It's True." banner on a quiz whose answer was "False" | Independent review |
| Dec 5 | 1929 post | "25 years vs 8" compared a Sept-1929 price-only figure with year-end-1928 total return | Independent review |
| Dec 5 | 1929 slide 3 | "Every 30%+ crash" left out intra-year crashes (1987, 2020); now "year-end drop" | Independent review |
| Dec 5 | Asset classes slide 3 | "After inflation the gap is wider": false, inflation scales every asset equally | Independent review |
| Dec 5 | Asset classes | "Cash doesn't protect from inflation" contradicted the data (T-bills $1.37 real) | Independent review |
| Dec 5 | Housing | "First-time buyers" when data is all under-40 households; ratio ignores rates and home size | Independent review |
| Dec 5 | Every-year post | 12% arithmetic average shown without the ~10% compounded rate | Independent review |
| Dec 5 | 1929 slide 3 | "Took years, not decades" contradicted the post's own 16-year figure | Visual/claim re-read |

Lessons: never type a number into a label or caption; compute it. Compare like with like (same start point, same measure). Check every "after inflation" and "every/all" claim literally.

## Reel ending (owner, Dec 6: "Get rid of the last pic of our brand and give people more time to process the post, extend the final pic of the graph post")
- No brand end card. Pass card_at beyond T in reelkit.save (e.g. card_at=999) so the hourglass card never shows; the brand bar along the bottom stays.
- Hold the finished chart and payoff text on screen for at least 12 seconds after the last line appears. Typical Reel: animation done by ~10s, total length ~24s.

## Simple comparison Reels (owner, Dec 6: "I still think these are too difficult to understand"; picked the small graph version: "Lets utilize bar graphs to visualize final outcomes where appropriate"; "Make sure the reels are long enough to let people process them")
- Template: engine/simple.py. One-line title setup, one subtitle with the money put in, two big numbers, two plain lines racing, then a bar chart of the final outcomes with one dashed "put in" line, then ONE takeaway sentence. Details and caveats go in the small footnote and caption.
- No dashed put-in lines on the line chart, no live counters, no year markers or shaded windows, no extra legends.
- Timing: 2.5s opening hold showing what each person puts in, 9s line race, bars at ~13s, takeaway at ~15.5s, total 34s (about 18s on the final bars).
- Bar charts of final outcomes are the default ending for any comparison where one is appropriate.
- Name every asset exactly (owner asked "Cash or treasuries? Specify"): say "3-month Treasury bills", never "cash", when the data is T-bills.

## Reading time and hooks (owner, Dec 6: "The timing of slide 2 and 3 of the first one is too fast to read"; "Just the money numbers seems stupid, what about a grabbing text"; "Less cheesy synth")
- Every text beat stays on screen for 0.4s per word, with a 2.5s minimum. Captions that follow a chart race get their own time slice, so the race slows down for each one (see seg_x in hook_bea.py / hook_ath.py, stored in project files research/ath-vs-dips/).
- Open with a short, grabbing text hook, not just the numbers. Owner's pick: "The worst investor in history still won."
- A/B test running: word-by-word hook reveal (Bea vs Carl) vs the whole hook at once (Hank vs Dina). Tags "Hook test: word reveal" and "Hook test: instant". Neither is the default until Growth reads the skip rates.
- Music (owner, Dec 6: "Just make sound that doesnt have as much terrible fake drum"): engine/music.py is now a calm bed with a soft pad, slow chords and sparse piano-like notes, warm low-pass, no drums or beat, and a gentle swell at the bar reveal (MUSIC_SWELL env). The old synth is kept as music_synth_old.py, never use it. Real licensed tracks from the owner may replace it.
- Hank vs Dina timing: 0.6s per word with a 3.5s minimum (owner said 0.4s was still too fast). Use 0.6s per word for all beats.

## Person color coding (owner, Dec 6: "Going forward, color code every sentence about the person so it matches with the chart and legend")
- QC check: every on-screen sentence about one person is in that person's color (same as their line, bar, medallion and legend). Hooks about one person use their color. Sentences about both, or neither, stay white. Never put two people's sentences in one text block; split them into separate lines.

## Simple 4-beat template: DEFAULT for people comparison Reels (owner picked it Dec 6 over the race version)
- engine/simple4.py: 1 hook, fully visible; 2 one line per person, in color, with medallion; 3 two bars with big numbers only (no line chart, years or captions); 4 one plain takeaway held about 10s. About 25 to 30s. Caveats go in the caption, not on screen. Takeaways state a lesson, never a directive.
- Every sentence about a person stays in that person's color (see Person color coding).
- Accent icons (engine/icons.py, owner Dec 6: "add some bright accent icons"): flat shapes drawn in code, never clip art or emoji. One icon to the right of each person line in that person's color (pick one that shows their rule: record_high, hourglass), a green coin by the put-in line, a bright bulb by the takeaway. Each pops in with its beat. Max 4 icons per Reel.
- Music (owner, Dec 6: "a little less sad"): engine/music.py is a hopeful major-key bed (C G Am F or C F C G, 4s chords), warm pad, soft rising piano arpeggio every 0.5s, no drums. The older minor bed (music_calm_minor_old.py) and the synth (music_synth_old.py) are retired.

## Reels safe zone (added Dec 6, after the first Reel went live)
- Instagram covers the bottom ~450px (caption, name, "View insights"), the right ~150px (like, comment, share) and the top ~230px of a 1080×1920 Reel.
- Every title, number, chart, payoff line and the brand bar stays inside x 0.065–0.86, y 0.245–0.88 (figure fractions). The space below that is background only.
- `reelkit.check_safe()` runs automatically on 5 frames of every Reel before rendering and stops the build if anything crosses the line. Never bypass it.
- QC round 3 for Reels includes a frame sheet with the unsafe zones shaded red.
- Titles max 2 lines, payoff max 2 lines.
- Carousels (1080×1350) have no overlay in the feed. The profile grid crops to 3:4 (about 34px off each side), so keep text ≥ 70px from the left/right edges.

## FIRE, Tested research queue (all backtests on 1928-2025 data, assumptions on the image)
- DONE No. 01: safe withdrawal rate by retirement age (engine/swr_age.py, engine/fm01_swr_age.py).
- DONE No. 02: savings rate vs years to independence (Maya 10% vs Jay 50%), engine/reel_fm02.py, published Dec 6.
- Stock/bond mix vs worst-case rate: 100% stocks had a LOWER worst case than 75/25 (1929 start).
- DONE No. 05 (Dec 21): flexible spending, cut-only version (queue/daily/2026-12-21-fire05-flex/fire05_data.py, Damodaran histretSP retrieved Dec 21). Results: one-year 10% cuts barely help (from 5%: 24 of 59 ran out vs 27 fixed); permanent 10% cuts never ran out but ratcheted spending to about a third; 5% permanent cuts ran out 8. Follow-ups: a guardrail version that also raises spending 10% after good years (Guyton-Klinger style; find the highest start rate with 0 run-outs and its worst-year spending); 30-year version (Flo spent more than Wes in only 2 of 69); 'how many cuts a retirement needed' bar race.
- Coast FI: how much by 30 grows to 25x spending by 65 without another dollar.
- DONE No. 04 (Dec 14): sequence risk with two real retirees, same 30-year return (1969 vs 1996), queue/daily/2026-12-14-fire04-same-return/fire04_data.py. Follow-ups: flexible spending as the fix for a bad first decade (how much a 10% cut after a losing year changes 1965 to 1973 starts); a 40 and 50 year version (early retirees); 'what the first 10 years told you' carousel with all 69 starts. Caution from review: 'no positive-decade start ran out' holds only for 60/40 with start-of-year withdrawals (100% stocks: 1929, 1930 ran out; end-of-year timing: only 2 of 69 ran out).
- Fees: 1% a year vs 0.05% on the safe rate and on years to independence.
- DONE No. 03 (Dec 7): cash buffer. 2-year T-bill cushion vs none, 60/40, $1M, $40K real, 40 years: typical left $1.02M vs $1.39M, less in 50 of 59 (never more), ran out 12 vs 9; 1-year 9, 3-year 15. engine/fire03_research.py, build_fire03.py.
- Next FIRE ideas: flexible spending (cut 10% after a down year); Coast FI; 50-year horizon version of the cushion test (2-year cushion ran out in 21 of 49 vs 12 of 49 with none; recheck before use).
| Dec 6 | FIRE 01 slide 1 | "Retire 30 years earlier. Spend about 13% less." true only for the worst start year (median gap ~24%) and read as advice; now "cut the worst-case budget only about 13%" | Independent review |
| Dec 6 | FIRE 01 slides 2, 4 | "Barely moves" / "half a point" true only for the worst case; now say "worst-case" | Independent review |
| Dec 6 | FIRE 01 slide 3 | Headline said "failed" while chart showed share that lasted; chart flipped to share that ran out | Visual/clarity check |
| Dec 7 | FIRE 03 research | Cushion sim used max(v - W, 0): once the 60/40 pot hit zero, unfunded spending was dropped while T-bills sat unused, inventing 'lasted longer in 8 of 9'. True result: ran out 12 vs 9. Lesson: in any two-pot sim, pay shortfalls from the other pot and count 'out' when the total can't fund the year | Independent review |
| Dec 7 | FIRE 03 caption | 'after a year her portfolio fell' (rule is after-inflation loss); 'typical one left Cara and Nate' implied one retirement; '1-year cushion ran out in 9' needed 'same as Nate' | Independent review |
| Dec 7 | FIRE 03 frame | 'Nate's 9 failures' jargon; Cara line wrapped to 3 lines splitting '3-month T-bills' | Independent review + visual check |
| Dec 6 | FIRE 01 slide 4 | Missing past-performance line; CTA "before you pick a number" nudged personal use | Independent review |
| Dec 8 | IR02 research | Hiking-cycle definition was fragile in the 1980s: 'first cut after the first hike' made a 5-month 1983 cycle, and 12-month-gap chaining merged 1983 to 1989; the right 1983 to 1984 window flips the winner to T-bills. Now 1994 on (Fed began announcing decisions), cycle = first hike to first cut after the last hike, and the caption reports the 1980s cycles | Data recheck + claim audit |
| Dec 8 | IR02 caption | Named only 1987 among pre-1994 cycles; T-bills also won 1983 to 1984 under most datings. Now lists all three (6 of 9) | Independent review |
| Dec 8 | IR02 hook and image | 'Last 6 cycles' ignored the cycle running since Sept 2026; now 'completed' | Independent review |
| Dec 8 | IR02 frame | Context line overlapped chart top; value labels touched the next bar; winner-colored year labels unexplained | Visual check + independent review |

| Dec 9 | TF06 legend and caption | 'bigger worst year' could read as a bigger gain; now 'deeper worst-year loss' | Independent review |
| Dec 9 | TF06 frame | No decision beat on screen; '...took 30+ years' implied a fixed wait; now drift line plus 'Over 30+ years it usually did end with more' | Independent review |
| Dec 9 | TF06 caption | Risk claim had no size (typical gap ~2 pts at 20y); 50/50 and 70/30 note true only at 20y; hook didn't say 'more than what' | Independent review + claim audit |
| Dec 9 | TF06 frame | Legend crowded 100% labels; chalk.py header and legend sat outside the Reels safe zone (headline centered at y 1690 px, x past 929); new engine/chalk_pairs.py keeps all text inside and checks it | Visual check |
| Dec 11 | FI02 caption | "More stocks didn't mean more run-outs" false in general (100% stocks ran out 5 times at 4% vs 3 and 4); scoped to 90/10 vs 60/40 | Independent review |
| Dec 11 | FI02 headline | Result held at 30 years but reversed at 20 to 26 years (e.g. 20 years at 5%: 60/40 ran out 5 times vs 8); headline now "Over 30 years" with the short-horizon line on screen and in the caption. Lesson: test every backtest headline across horizons, not just the default 30 | Independent review |
| Dec 11 | FI02 caption | 1929 exception note missed 1930 at 4.5%; medians shown to the cent ($3.19M) now "about $3.2M" | Independent review |
| Dec 11 | FI02 frame | Send line replaced the chart definition on the final freeze frame and wore Buffett's gold; now replaces only the second subtitle line, in white (chalk_pairs send=) | Independent review (2 passes) |
| Dec 11 | FI02 frame | 'of 69' label touched 'year' descender; bulb lines at two sizes (chalk_pairs now sets them equal); 60/40 named in gold in the headline | Visual check + color-key check |
| Dec 12 | PT02 frame + caption | 'Out of 100 people aged 65' read as one mixed group; data is per 100 men and per 100 women | Independent review |
| Dec 12 | PT02 headline + caption | '1 in 4' for 24.1% now 'about 1 in 4' | Independent review |
| Dec 12 | PT02 takeaways | 'Men: 1 in 4 reach 90' dropped the 'already 65' condition (from birth it's 19%) | Independent review |
| Dec 12 | PT02 frame | Money line compared 90 with the at-birth average (11 years); now 'A 65-year-old man averages 18 more years, not 11' | Independent review |
| Dec 12 | PT02 frame + caption | Send line vague and too wide; caption hook didn't say 2023 death rates | Independent review |
| Dec 12 | PT02 frame | Send line hid the source line; Women legend crowded the 74 label; men's last line in white (chalk_pairs now has last_col) | Visual check + color-key check |
| Dec 13 | ES02 frame | Value labels crowded the legend; Kalam '1' read as a slash (values now Patrick Hand) | Visual check |
| Dec 13 | ES02 frame | No on-screen definition of the Sahm rule; added a 2-line definition | Clarity check |
| Dec 13 | ES02 caption | Strict-above-0.50 note hid that 1973 becomes 7 months and 1976 stops being a false alarm (that reading was exactly 0.50) | Independent review |
| Dec 13 | ES02 money line | "Savings built after the alarm started late" overclaimed and implied advice: in 7 of 9 most of the unemployment rise came AFTER the alarm. Rebuilt the takeaway on that computed base rate | Independent review |
| Dec 13 | ES02 send line | "waiting for a signal to save" nudged a saving decision; now neutral | Independent review |
| Dec 13 | ES02 frame | Subtitle descenders overlapped the next line; chalk_signal sub_gap= added | Independent review |
| Dec 13 | ES02 caption | "Late for the economy but early for jobs" unqualified (false for 1980, 2020); 1976 "so far"; jobless-rise definition incomplete | Independent review (recheck) |
| Dec 13 | ES02 frame | No source line on the image; chalk_signal source= added | Compliance check |
| Dec 14 | FIRE04 caption | "First 10 years mattered more than the 30-year average" overclaimed: overall the 30-year return correlates slightly more with end wealth (0.78 vs 0.73 rank corr.); rescoped to running out (36 lower-return retirements lasted) | Claim audit |
| Dec 14 | FIRE04 caption | Base rate one-sided; added "6 of the 10 with a losing decade still lasted" | Claim audit |
| Dec 14 | FIRE04 frame | Send line would replace the bar definition on the final frame; legend crowded the $1.26M label | Visual check |
| Dec 14 | FIRE04 headline | "averaged 5.6%" reads as a simple average (6.4% vs 6.1%); now "earned" with the compounded definition on screen | Independent review |
| Dec 14 | FIRE04 frame + caption | "run-outs" awkward, "losing decade" undefined, counts valid only for this exact plan, no usable lever; reworded, defined, scoped, $35K line added | Independent review |
| Dec 15 | NVH03 caption hook | "a drop that size" (11.6%) came in more years than not: false, 11.6%+ came in 48 of 99; now "10% or more" | Claim audit |
| Dec 15 | NVH03 caption | "the two indexes track closely" unverified; now "different measures" | Claim audit |
| Dec 15 | NVH03 frame | Headline auto-shrank too small; bar definition line would be replaced by the send line | Visual check |
| Dec 15 | NVH03 caption | Money paragraph ("how much you'd need to keep elsewhere so a drop doesn't force a sale") read as personal advice; now base rates | Independent review |
| Dec 15 | NVH03 frame + caption | "normal year, not a rare one" (X-not-Y tell), "a different story", "Save this for the next time stocks drop 10%" (implied forecast) | Independent review |
| Dec 15 | NVH03 frame | S&P 500 price drop shown beside total-return CRSP history without "price only"; send line had no gap above legend | Independent review |
| Dec 15 | NVH03 caption notes | "daily closes" for a return-built index; near-flat up years (2015 +0.2%) not disclosed | Independent review |
| Dec 16 | TF07 labels | 'Tech' covered only Business Equipment (software is in Services); now 'tech hardware' | Claim audit |
| Dec 16 | TF07 caption | 'How fast an industry grew' but the measure is slice of market value | Claim audit |
| Dec 16 | TF07 frame | Source line overlapped two-line group labels; bulb lines hit the last line; recheck: 3-line bulb hit the source | Visual check (2 passes) |
| Dec 16 | TF07 caption | Near-tie depends on the end month (Oct 2026 tobacco +11.9%, tech hardware -8.1%; Sep: tech ~21% ahead); top-two selection undisclosed; year-end swap count unlabeled; recreation 'grew' by a hair; taxes on dividends; 5 firms; 'What this means for your money' | Independent review |
| Dec 16 | TF07 frame | Price-only line lacked 'after inflation'; labels narrower than definitions ('cigarette makers') | Independent review |
| Dec 17 | AA04 frame | 5 bar pairs too narrow: value labels touched and hit a sparkle, mixed label sizes; cut to 4 pairs, new chalk_signal bw_frac/pair_sep/lab_w/vsize | Visual check (2 passes) |
| Dec 17 | AA04 caption | 'Losses of up to 42%' was the worst 5-year window, deepest year-end drop was 55%; 'because the bonds lost' causal; '14 years or more' tested only to 40 | Claim audit |
| Dec 17 | AA04 headline + bulb | 14-year crossover a near tie (-21% vs -23%); now '15 to 40 years' with 14 disclosed | Independent review |
| Dec 17 | AA04 caption | Hook read as an instruction; 'Save this for the next time someone calls 60/40 the safe choice' argued a side; worst windows differ by mix (Owen +41% in Ivy's worst 20 years) undisclosed; U.S.-only, overlap, year-end and lump-sum caveats missing | Independent review |
| Dec 17 | AA04 frame | Closing line 'decided which mix was riskier' overclaimed; '60/40' jargon in headline; 'worst' could read as a floor (now 'worst U.S. result') | Independent review |
| Dec 18 | MM01 frame | '$' rendered as matplotlib math text ('Mae's 1,000bought249'); bars grew into the legend; year sub-labels collided with the source line; two-line last line too small; reworded headline and bulb lines auto-shrank (shortened) | Visual check (3 passes) |
| Dec 18 | MM01 caption | 'mattered as much as how big it was' unsupported; Social Security 'yearly raise' (COLA can be zero); deflation years incomplete | Claim audit |
| Dec 18 | MM01 headline | 'Back to the Future jumped 30 years twice' not literal (the films have more 30-year jumps); now 'Two Back to the Future trips, 30 years each' / 'the first two films each jumped 30 years' | Independent review |
| Dec 18 | MM01 caption | Save line 'a fixed $1,000 ended up buying $207' (it bought what $207 bought at the start); dangling 'one'; disclaimer shared a line; '1946 to 1989' looked picked (true run 1932 to 1989); '4x' ambiguous (now 'quadrupled'); weak money beat; overlap and 11-month 2025 notes missing | Independent review |
| Dec 19 | PT03 frame | Two-line closer crossed the bottom safe line; tall value labels crowded the legend; bulb lines crowded the source line; recheck: subtitle line 2 auto-shrank smaller | Visual check (2 passes) |
| Dec 19 | PT03 caption | Survival-weighted gain from a yearly start-of-year approximation (12%/19%); monthly gives 11%/18% | Data recheck |
| Dec 19 | PT03 caption | Women past the 2% break-even 64% was method-dependent (63%); break-evens 82.7/84.3 falsely precise, now about 83/84 with robust shares | Independent review |
| Dec 19 | PT03 caption + frame | 'What this means for your money' and 'Send this to someone deciding when to claim' read as personal advice; now 'Why it matters' and a neutral send line | Independent review |
| Dec 19 | PT03 frame | Value labels touched ($386K$446K); subtitle 'by the age each one dies' read as different ages; headline 'about 80' while the 80 bars still showed Dee ahead (now 'just after 80') | Independent review |
| Dec 19 | PT03 frame + caption | Closer 'only for those who died before 80' and the weighted-total claim lacked the no-investment-return assumption; longevity-insurance and funding-the-gap caveat missing; 'waited to' vs 'until', 'got nothing' | Independent review |
| Dec 20 | ES03 frame | Two-line closer crossed the bottom safe line; source line hit bulb line 1; $759K label crowded the legend; send line replaced the bar definition; Kalam '1' in bulb lines (chalk_signal bulb_fp= and source_dy= added); headline 1 auto-shrank | Visual check (3 passes) |
| Dec 20 | ES03 caption | 2,497 characters, over Instagram's 2,200 limit; trimmed to 1,948 | Independent review |
| Dec 20 | ES03 caption | "inverted in 1966, 1969..." not literal (spread was negative in other years too); now "a new inversion (the first in a year or more) started in" | Independent review |
| Dec 20 | ES03 frame + caption | Image alone could read as endorsing timing: added "no taxes or fees" and "7 by under 4%" of the 21 winning waits | Independent review |
| Dec 20 | ES03 caption | "Jo's extra months landed on rebounds" (2 of 8 were declines, now "mostly landed on rising markets"); 2020 recession pandemic note; "no recession so far" now NBER-dated; CTA implied the post called the curve foolproof; #markettiming dropped; "count the 9th signal" read as an instruction | Independent review |
| Dec 20 | ES03 frame | "2.7x more money" ambiguous (3.7x); now "2.7x as much money"; send line crammed above legend; source line 15px under axis labels | Independent review (recheck) |
| Dec 21 | FIRE05 frame | Legend collided with value labels; $36K/$40K labels touched (cut to 3 groups, wider pair gap); send line crammed above legend; subtitle descenders crowded; closer crossed the bottom safe line (check_safe stop); source line crowded bulb line | Visual check (5 passes) |
| Dec 21 | FIRE05 frame + caption | 'Losing year' undefined on screen; 'cuts gave full protection' unscoped | Claim audit |
| Dec 21 | FIRE05 caption + frame | Cut-only rule vs guardrail rules that also raise spending undisclosed (strawman risk), send line invited that reading; Wes's $1.40M leftover and Flo's $11K worst year missing; 'ran out 9 times' read as one person; '59 retirements' unexplained; Wes's median $40K bar hid 9 at $0; '12 losing years' vs 11 typical cuts; 5% sentence read as Flo running out; partial-year counting undisclosed; stock phrasing | Independent review (2 passes) |
| Dec 22 | IR03 frame | 6.2% label hit the legend; closer crossed the bottom safe line (check_safe stop); headline 5.28% vs labels 5.3%; source line crowded bulb line and group labels | Visual check (3 passes) |
| Dec 22 | IR03 caption | TIPS 'lower stated rate' not always true; caption over 2,200 characters twice | Claim audit |
| Dec 22 | IR03 caption + frame | $5,474 counted principal only (ignored interest, overstated Ned's loss; now interest-reinvested $9,157 vs $13,039); send line replaced the 'Bars: % a year' definition on the cover; 88 overlapping months read as independent tests; pick note inaccurate; 'points' undefined; TIPS one-sided; template phrases | Independent review |
| Dec 23 | TF08 frame | Legend overlapped the 14 of 18 label; closer crossed the bottom safe line (check_safe stop); send line replaced the bar definition; value labels shrank then touched after adding 'beat' | Visual check (4 passes) |
| Dec 23 | TF08 caption | '1940s' cluster included 1950 and 1951; 'money needed within a year of a spike' muddled the hold timing | Claim audit |
| Dec 23 | TF08 frame + caption | Spike-year result picks years by their own CPI (hindsight): added buy-the-January-after version (12 of 19 at 1 year); no all-starts base rate (82 of 85); 17 of 17 cutoff-dependent (1968 at 4%); 'typical one lost 5%' read as the typical loser (-13.8%); red bar '7 of 19' vs headline '12 of 19' (labels now 'N of M beat'); send line edged toward advice; U.S.-only caveat; closer overclaimed | Independent review |
| Dec 23 | TF08 caption | 'Any 15-year start did about as well' not literal; 'money needed within a year' contradicted the hindsight paragraph; note on shrinking totals lost in rewrite | Independent review (recheck) |
| Dec 24 | AA05 frame | Bar values passed in dollars (135,000px bars, safe-zone stop); $1.07M/$1.38M labels touched and crowded the legend; subtitle descenders crowded the next line | Visual check (3 passes) |
| Dec 24 | AA05 caption | Hook 'both kept half their savings in stocks on average' contradicted the balance-weighted 37% vs 64% | Claim audit |
| Dec 24 | AA05 frame + caption | Framing implied the order of the mix drove the result (steady 64% beat Theo 53 of 59) and read as endorsing the reverse path; closer now 'The order wasn't the edge. The money in stocks was.' | Independent review |
| Dec 24 | AA05 caption + frame | No-retirement-modeled note missing; 14 vs 4 hid the 3 market years behind it; Best bars compare different stretches; 'weighted by dollars invested' wrong (balance); 'overlapping', 'with dividends', unclear risk line, clunky year list | Independent review |
| Dec 24 | AA05 frame | Recheck: closer 'how little money she had in stocks' overclaimed (37%); 'near the end' vague | Independent review (recheck) |
Lesson (Dec 24): when two paths share a simple average but differ in timing, check the balance-weighted exposure and a flat mix at that exposure before crediting the timing.
| Dec 25 | FI03 frame | Closer crossed the bottom safe line (check_safe stop); headline line 1 auto-shrank (shortened twice); 'Typical' descender touched '20 years' (chalk_signal lb_gap= added); source line crowded labels and bulb | Visual check (3 passes) |
| Dec 25 | FI03 caption | 'about a third' for 29%; 'stopped fixing gold at $35' not literal | Claim audit |
| Dec 25 | FI03 frame + caption | 'ended ahead over 20 years' read as 'had a gain' (now 'beat it'); hindsight (mix built around 1980) and gold's post-peg jump undisclosed; long-bond proxy flatters 2022; pre-1972 window ambiguous; 'Typical' undefined; worst years not labeled after inflation; non-literal why-it-matters; $18.8K/$20.0K labels near-touching | Independent review |
| Dec 25 | FI03 frame + caption | Bottom block still cramped (chart raised); 'after the 1970s' loose | Independent review (recheck) |
Lesson (Dec 25): a mix holding gold looks best from 1972 because gold's one-time jump after the $35 peg ended sits in the first stretches; always show the from-1975 and pre-1972 results and say the mix was designed after the 1970s.
## Daily idea lab (owner, Dec 6: "keep pushing and exploring new ideas daily")
A scheduled task runs every day at 5:53pm ET. It researches one new idea, builds it as a finished draft with all 6 quality-control rounds, and saves it to queue/daily/ (queue.json, status "ready" once QC passes, "shelved" if it fails). It never touches Buffer.
Rotation: Mon FIRE · Tue News vs. History or Interest Rates · Wed Market History or True or False · Thu Asset Allocation · Fri Famous Investors or Money at the Movies · Sat Population Trends · Sun Economic Signals (hold lifted Dec 7, normal QC and auto-scheduling; check FRED releases that week for indicators at historical extremes or turning points). Also every day: if a FRED indicator released today hits a record or crosses a historical threshold, add it to the Economic Signals list.
The weekly growth manager plans each week from the best "ready" items in queue/daily first, marks them used, and keeps the alternating Reel/carousel rhythm.

## The Mix research queue
- DONE No. 01: after inflation, 10-yr Treasuries fell 56% (1940-81) vs stocks 55% (1928-31); every 10-90% mix fell less.
- DONE No. 02: international (MSCI EAFE) beat the U.S. in 27 of 56 years; ahead in 31 of the first 41 year-ends; U.S. ahead for good since 2011.
- Emerging markets since 1988: biggest swings, best and worst years (intl_data.EM).
- REITs vs stocks since 1972; gold vs stocks; small vs large; value vs growth (needs a source: Ken French library is blocked from the shell; use the cloud browser on a page that shows the table, cross-check 2 years against the index provider).
- A U.S./international 50/50 split vs either alone (1970-2025: 10.4% a year vs 11.1% and 9.3%).
- Cash (T-bills) after inflation by decade.
Data note: intl_data.py comes from Novel Investor's historical-returns table (read in the cloud browser), with MSCI EAFE 2012/2013 cross-checked against MSCI's factsheet. Its S&P 500 column differs from Damodaran by up to 1.1 points a year: never mix the two sources in one post.
| Dec 6 | The Mix 01 slide 1 | "Bonds fell as far as stocks" true only for year-end data; added "(year-end values)" and an intra-year caveat | Independent review |
| Dec 6 | The Mix 01 slides 1-2 | "41 years down" vs "51 years below" read as a contradiction; both now say falling years and recovery year | Independent review |
| Dec 6 | The Mix 01 slide 2 | "Back by 1936" hid that stocks slipped below again in 1937 and 1940-43 | Independent review |
| Dec 6 | The Mix 02 slide 3 | "Until 2008, international was ahead" false: U.S. was ahead 1997-2004; now "31 of the first 41 years" | Data recheck |
| Dec 6 | The Mix 02 slide 2 | "Leader switched decade by decade" false (70s-80s and 2010s-20s had the same leader) | Independent review |
| Dec 6 | The Mix 02 slides 1, 4 | 2007/2008 split started the second period at international's relative peak; re-split at 2010/2011 | Independent review |
| Dec 6 | The Mix 02 | "Average yearly return" was compounded; "took the lead for good" read as a forecast | Independent review |

## Deep dive on new data (Dec 6)
Built: Prices vs pay since 2000 (Reel, Mon Dec 7), Interest Rates No. 01 (carousel, Wed Dec 9), Asset Allocation No. 03 small value vs big growth (Reel, queued).
SCRAPPED: "Minutes of work for groceries, 1980 vs today" True or False Reel. From 1980 every staple takes less work; from 2000 eggs, coffee, gas and ground beef take MORE. 1980 was an oil-shock year, so the verdict depended on the start year. Never revive it with a single base year; a fair version would show the full minutes-of-work line for each item over time.
Ideas waiting on more data: generational wealth at the same age (Fed DFA: Boomers held 19.9% of U.S. wealth at avg age 35, Millennials 9.2%) needs Census population by generation to adjust for each generation's share of adults before it can be published. Mortgage payment vs income is done (IR01). Minimum wage in real terms: factual, but politically charged; skip unless purely historical.
Data notes: FRED MEHOINUSA672N is REAL income; use MEHOINUSA646N (nominal) with nominal prices. MSPUS is the median price of NEW houses sold, not all homes. BLS CPI tech categories are quality-adjusted; say so on screen.
| Dec 6 | ES01 money line | "Record gloom ... came too late to warn" false: only the 1980 recession low was a record; also read as a call that a recession has started | Independent review |
| Dec 6 | ES01 headline | "after every recession" had no scope (chart is 1978 on); now "Since 1978" | Independent review |
| Dec 6 | ES01 caption | "Sparser readings back to 1953 show the same pattern" overstated (1973 low came 14 months in); cut | Independent review |
| Dec 6 | ES01 caption | "Lowest readings on record" needed the 2024 survey-change caveat and Michigan's own view next to it | Independent review |
| Dec 6 | ES01 caption | "66.9 to 89.1, nowhere near those lows" ambiguous; now "well above where it later bottomed" | Independent review |
| Dec 6 | ES01 footnote | Window definition ambiguous; NBER after-the-fact dating not mentioned | Independent review |
| Dec 6 | ES01 frames | +7 and +1 labels collided with line; recession bands showed before the line reached them; x ticks 1980/2000/2026 uneven | Independent review + visual check |
| Dec 6 | ES01 animation | Eased line race put 2 of 6 dots on screen by 0.5s; switched to a linear race | Visual check |
| Dec 6 | Deep dive | Real income series (MEHOINUSA672N) paired with nominal prices; caught before build, switched to MEHOINUSA646N | Data recheck |
| Dec 6 | Interest Rates 01 | "7.2% is normal" held since 1971 but since 2000 rates were higher only 5% of weeks; now says both. "1984 peak" was just the first year of data; low year was 2020 not 2021 | Independent review |
| Dec 6 | Groceries Reel | Verdict flipped with base year (1980 oil shock); gas isn't a grocery; scrapped | Independent review |
| Dec 6 | Prices vs pay Reel | Left out gasoline (+240%, a good that outran pay); "goods got cheaper by 90%" needed quality-adjustment caveat; wage measure not named | Independent review |
| Dec 6 | Small value Reel | Missing past-performance line; value defined imprecisely | Independent review |
| Dec 6 | STOP01 caption (published) | Said Sam lost when his first ten years were rough; false for 1953 to 1962 starts (strong first decade, weak later decades). Owner asked to edit in app | Post-publish recheck |

## New categories (Dec 6)
### Population Trends (theme: moss, label "Population Trends")
- Demographics: aging, fertility, births, life expectancy, labor-force participation.
- Data: FRED World Bank series (SPPOP65UPTOZSUSA, SPPOP0014TOZSUSA, SPDYNTFRTINUSA, SPDYNCBRTINUSA, SPDYNLE00INUSA), POPTHM, CIVPART. Census www2 still blocked; retest weekly.
- No. 01 built: 65+ vs under-15 crossing (2024). queue/population-trends/.
- Queue: fertility below replacement since 2008; birth rate halved since 1960; life expectancy +9 yrs; generational wealth at same age (needs Census).
- DONE No. 02 (Dec 12): life expectancy at birth vs at 65 (SSA 2023 period life table, queue/daily/2026-12-12-pt02-live-to-90/pt02_data.py). SSA works through WebFetch only (ssa.gov is blocked from the shell); cross-check the life table against Trustees Report Table V.A4.
- DONE No. 03 (Dec 19): Social Security at 62 vs 70 against the life table (queue/daily/2026-12-19-pt03-claim-62-vs-70/pt03_data.py; SSA table4c6 and Benefits Planner via WebFetch, find the links with WebSearch first). Follow-ups: 62 vs 67 and 67 vs 70 break-evens (78.7 and 82.5 with no return, computed Dec 19); couple version with the survivor benefit (the higher earner's claiming age sets the widow's check); the break-even under 1960 death rates vs 2023 (how longer lives changed the answer; needs the 1960 period table from the Trustees Report). Always state the no-return assumption on screen and show the 2% and 3% invested-check break-evens in the caption; never frame it as when to claim.
- Follow-ups from No. 02: gains 1960 to 2023 at birth (+9.1 men, +7.9 women) vs at 65 (+5.2, +4.8) from V.A4 (recheck; 1960 row 66.7/73.2 and 12.9/15.9, 2023 row 75.8/81.1 and 18.1/20.7); couple version (at least one of a 65-year-old man and woman reaches 90: about 51% if independent) as a people comparison; tie to the FIRE backtests (how often 4% lasted 25 years, i.e. to 90, from 65).
### Economic Signals (theme: graphite, label "Economic Signals"): hold lifted Dec 7
- Leading indicators at historical extremes or turning points as data releases: yield curve, Sahm rule, claims, permits, sentiment, hours, CFNAI, NFCI, HY spreads, lending standards.
- Rules: history only. Show the full hit AND miss record. Never say what happens next; no recession, rate or asset calls. Caption line: "Past signals, not a forecast."
- Owner gave the go-ahead Dec 7: publish through normal QC and auto-scheduling.
- No. 01 built Dec 6 (ready; hold lifted Dec 7): queue/daily/2026-12-06-es01-sentiment-lows. U. of Michigan sentiment low came 1 to 10 months after the start of all 6 recessions since 1978; 2022 phone-era low had no recession. Caveat: 2024 phone-to-online switch.
- Signals list (records and thresholds seen in releases):
  * Consumer sentiment (UMCSENT): 44.8 in May 2026 is the lowest since the survey began in 1952; the 5 lowest readings are all 2026 (after the 2024 online switch). Latest on FRED: 48.0 (Oct 2026).
  * Initial jobless claims (ICSA): 181,000 for the week of Nov 28, 2026 (released Dec 3), the lowest since 1969. Idea: claims at 50-year lows vs the record of what came after, scaled per worker (the labor force is far bigger than in 1969).
  * Building permits (PERMIT): 1.297M in Oct 2026, down from 1.398M in Sept. Watch for a sustained drop.
  * Yield curve: 10-year minus 3-month (T10Y3M) +0.67 on Dec 4, 2026; +0.51 on Dec 11; positive.
  * Dec 11 check: no new records. 10-year Treasury back under 5% (4.93 on Dec 10); claims 193,000 for the week of Dec 5 (up from the 181,000 low).
  * 10-year Treasury (DGS10): back above 5% since Dec 1, 2026 (5.01 on Dec 7); 2026 high 5.31 on Oct 5, the highest since May 2002. Fed target upper bound 4.00% after the Sept 17, 2026 hike (first since July 2023); decision due Dec 9.
  * Dec 13 check: no new records this week. Real-time Sahm rule minus 0.03 (Nov 2026), unemployment 4.0%; claims 193,000 (week of Dec 5); T10Y3M +0.51 and T10Y2Y +0.14 (Dec 11); NFCI minus 0.422 (Dec 4, loose); CFNAI minus 0.06 (Oct). Next claims release Dec 17.
  * Dec 17 check: initial claims 181,000 for the week of Dec 12 (released Dec 17), matching the Nov 28 reading; both are the lowest since May 24, 1969 (180,000). Week of Dec 5 revised to 195,000. T10Y3M +0.59 (Dec 17).
- DONE No. 02 (Dec 13): Sahm rule record (queue/daily/2026-12-13-es02-sahm-rule/es02_data.py). Follow-ups: same lead/lag chart for the yield curve (T10Y3M inversions: lead times were long and variable, a mirror-image story to the Sahm rule); jobless claims per worker at 1969 lows; how long unemployment kept rising after each alarm as its own Reel (9 to 24 months in 7 of 9).
- DONE No. 03 (Dec 20): yield curve inversion as a sell rule, wait-length sensitivity (queue/daily/2026-12-20-es03-yield-curve-wait/es03_data.py; GS10 minus TB3MS monthly, Ken French CRSP and T-bills). Results swing with every setting: gap rule 6/12/24 months gives 9/8/7 signals and 23/21/10 of 36 waits beating holding. Follow-ups: same test on the Sahm rule as a sell rule; the 10-year minus 2-year version (T10Y2Y from 1976); lead-time chart of all 8 inversions. Always show the full sweep, never one setting.
  * Dec 20 check (Sunday): no FRED releases today. Latest monthly spread GS10 minus TB3MS +0.85 (Nov 2026); T10Y3M +0.56 (Dec 18).
  * Dec 21 (Monday): FRED releases not checked this run (FIRE day); next Sunday run should review the week's releases.
  * Dec 22 check: 10-year Treasury (DGS10) 5.02% on Dec 21, back above 5% (GS10 Nov average 4.97%); no new record (2026 high 5.31 Oct 5). Fed raised its target to 4.00% to 4.25% on Dec 9 (second hike of 2026).
  * Dec 24 check: initial claims 181,000 for the week of Dec 19 (ALFRED), the third 181,000 reading in four weeks (Nov 28, Dec 12, Dec 19), tying the lowest since May 1969; no new record.
  * Dec 23 (Wednesday): CPI-U NSA 336.040 for Nov 2026, +3.7% from Nov 2025 (ALFRED vintage Dec 11; Oct 2025 is blank after the shutdown). No record.
  * Dec 25 (Friday, Christmas): markets and federal offices closed, no FRED releases today; nothing to add.
- Next ideas: claims at 1969 lows (above); yield curve inversions and lead times; high-yield spreads (FRED BAMLH0A0HYM2 only covers about 3 years now: need another source for history).
- Window rule learned on ES01: test every "low/peak came before/after X" claim with several windows (6/0, 12/6, 12/12, 24/12) and both recession conventions (NBER peak month vs FRED USREC first month); report the one used in the footnote.

## Every post must be useful for decisions (owner, Dec 6)
- Owner: "give content people can use to make actual investment decisions." Population Trends posts must also explain why the data matters for the economy and markets, not just show it.
- Every post ends with a "Why it matters" or "What this means" beat that links the data to a real money decision: how much to save, how long money has to last, how much risk a mix carried, how often a rule held up, what a choice cost historically.
- Write it as a tradeoff or a base rate the reader applies themselves ("a 60/40 mix lost X% in its worst year, stocks alone lost Y%"; "a 4% withdrawal ran out in Z of N 40-year periods").
- Limits stay the same: no buy/sell calls, no named funds or stocks to buy, no forecasts, no "you should" aimed at a reader's own situation. Caption keeps "Educational only, not financial advice."
- The weekly growth manager and the daily idea lab both apply this to every draft; QC round 1 now checks it ("Would a reader know what to do with this?").
- Backup: Cash Reel (reels/2026-12-week1d_G_cash.mp4), bumped from Sat Dec 12 by Population Trends No. 01; reuse in a later week.
- Dec 6 fix: the Dec 6 weekly run drafted Population Trends No. 01 again for Dec 16 (Buffer draft 6b15a2c8b623788d98c51a3e), but it is already scheduled for Dec 12. That draft is marked DUPLICATE. Fill the Dec 16 slot with Population Trends No. 02 (fertility below replacement since 2008, with a why-it-matters beat). Before drafting, always check Buffer for posts already scheduled with the same asset URL.
- Dec 6 fix: Asset Allocation No. 03 draft (Dec 20) caption now has its "What it means for your money" line.

## WINNING REEL STYLE: dark chalkboard cartoon (owner, Dec 9: best skip rate yet)
Reel: reels/2026-12-09_ERAS_CHALK.mp4 ("Half of the last 98 years, stocks barely beat inflation", sent Dec 9 8:54am). Make this the default look for Reels until something beats it on skip rate.
- Background: flat dark navy (about #0E1828), no gradient, no frame.
- Hand-drawn feel: handwritten font (Caveat-style) for headline, numbers and takeaway; wobbly sketchy bar outlines with hatch fill; slightly wavy baseline.
- Color does the explaining: bright green (#5FE08A-ish) = good, coral red (#FF6B5E-ish) = bad, yellow for sparkles and the lightbulb. Headline's key phrase in red with a hand-drawn underline.
- Stick figures on each bar: happy with arms up and yellow sparkles on green bars, sad under a rain cloud on red bars. They carry the emotion so the text can stay short.
- Big value label above each bar in its color; period labels below in muted gray.
- Ending: lightbulb icon + the "all together" number in green, then one short plain line ("Nobody got to pick their era.").
- Keep: safe zone, every number computed in code, one point per Reel, plus the why-it-matters beat.
- The builder script for this Reel is not in engine/ yet. The run that has it must commit it as engine/chalk.py; until then, rebuild the look from this spec and save the script.
- Its light-background twin (reels/2026-12-09_ERAS6_cartoon.mp4, sent 8:49am the same day) made the same point; never post two versions of one point.

## DAILY STYLE TEST: 1 stick-figure Reel + 1 non-stick-figure Reel every day (owner, Dec 9: "at least one a day, one non stick figure so we can continue to optimize")
- Every day from Dec 10: one Reel in the dark chalkboard stick-figure style (engine/chalk.py, generalized from reels/eras-cartoon/eras.py; Kalam + Patrick Hand fonts, fetch them from github.com/google/fonts if missing) and one Reel without stick figures (engine/chart15.py or the payoff-first 4-beat template).
- Slots alternate so post time doesn't bias the result: over each week, the stick figure takes 9 AM about half the days and 6 PM the other half (target: stick at 9 AM on even dates, 6 PM on odd). Dec 10 and Dec 11 both have the stick figure at 9 AM because the queue was already set; from Dec 12 on, follow the target.
- Tag every Reel in Buffer "Style: stick figure" or "Style: no stick figure" (plus Test A or B by slot). Analytics scores stick vs non-stick daily.
- Both styles keep all rules: about 15s, payoff on frame 1, every number computed in code, no AI tells, caveats in the caption, a reason to send at the end of the caption.
- engine/chalk_pairs.py (Dec 9 idea lab; Dec 11 added t0= for motion on frame 1, send= which swaps only the last subtitle line so the chart keeps its definition, head1_col=, and equal-size bulb lines): paired bars with a fixed mood per series (green cheer, red sad), auto-shrinking text, all text inside the Reels safe zone with a built-in check. Use it for any two-measure chalk Reel; chalk.py's own header sits partly outside the safe zone and should be moved down.
- chalk.py layout: headline payoff fixed on screen, bars grow left to right, winner or good bar gets a cheering figure with sparkles, bad bar a sad figure under a rain cloud, bulb takeaway, one plain last line. All text stays above y 500 px (inside the safe zone) and bars stay left of x 935 px.
- engine/chalk_signal.py (Dec 13 idea lab): chalk_pairs variant that allows negative bars (hang below the line; figure stands on the line), per-bar colors and poses, and takes base=, S=, legend_y=, bulb_y=, last_y=, sub_gap=, vfp= (font for value labels; Patrick Hand reads '1' better than Kalam) and source= (on-screen source line under the year labels). Fonts: github.com is blocked from the shell in scheduled runs; get Kalam and Patrick Hand with `npm pack @fontsource/kalam @fontsource/patrick-hand` and convert the .woff to .ttf with fontTools into /usr/share/fonts/truetype/google-fonts/.
- Lesson (Dec 13): chalk Reels before ES02 had no on-screen source line; the hard rule says every image carries one. Use source= on every chalk Reel.
- chalk_signal lb_gap= (Dec 25): gap below the baseline for the second group-label line (default 74); use 84 when a top label has a descender ("Typical").
