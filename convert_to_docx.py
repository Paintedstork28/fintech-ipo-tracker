"""Convert the fintech rerating article from markdown to .docx with formatted tables."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import re

doc = Document()

# -- Style setup --
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

def add_heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
    return h

def add_para(text, bold=False, italic=False, size=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    return p

def add_table_from_data(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(9)
    # Data rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = str(val)
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9)
    doc.add_paragraph()  # spacer
    return table

# ========== DOCUMENT CONTENT ==========

# Title
p = doc.add_paragraph()
run = p.add_run('The Great Fintech Rerating')
run.bold = True
run.font.size = Pt(24)
run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
run = p.add_run('Valuations, Revenue, and the Death of the Hope Premium')
run.italic = True
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
run = p.add_run('By The Painted Stork | March 2026')
run.font.size = Pt(11)
run.font.color.rgb = RGBColor(0x77, 0x77, 0x77)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

add_para('Between 2021 and 2025, something fundamental shifted in how fintechs are valued \u2014 both in India and globally. The era of \u201cvaluation first, revenue later\u201d is over. What replaced it is more rational, more brutal, and \u2014 for the first time \u2014 comparable across geographies.')
add_para('This piece uses data from 45+ fintechs (India and global, public and private) tracked over FY22\u2013FY25 to answer one question: Have valuations, revenue, and multiples moved in sync \u2014 or has something broken?', bold=True)
add_para('Spoiler: something broke. And it\u2019s a good thing.')

# ---- PART 1 ----
add_heading('Part 1: The Big Picture \u2014 India + Global', level=1)
add_heading('Aggregate Numbers (FY22 \u2192 FY25)', level=2)

add_table_from_data(
    ['Metric', 'India Fintechs', 'Global Fintechs'],
    [
        ['Avg revenue multiple (FY22)', '~40x', '~25x'],
        ['Avg revenue multiple (FY25)', '~12x', '~8x'],
        ['Multiple compression', '~70%', '~68%'],
        ['Avg revenue growth (FY22\u219225 CAGR)', '~45-55%', '~25-35%'],
        ['Avg valuation change', 'Flat to -20%', 'Flat to +20%'],
    ]
)

add_para('The punchline: Revenue grew 2-3x. Valuations stayed flat or fell. Multiples collapsed.', bold=True)
add_para('This isn\u2019t a crash \u2014 it\u2019s a rerating. In FY22, the market was pricing fintechs on hope. By FY25, it\u2019s pricing them on revenue. The companies didn\u2019t get worse; the lens got sharper.')

add_heading('Multiple Compression: India', level=2)

add_table_from_data(
    ['Company', 'FY22 Multiple', 'FY25 Multiple', 'Change', 'Revenue Growth (FY22\u219225)'],
    [
        ['PhonePe', '25.1x', '16.7x', '-33%', '4.6x (\u20b91,646Cr \u2192 \u20b97,631Cr)'],
        ['Razorpay', '39.1x', '20.7x', '-47%', '2.6x (\u20b91,481Cr \u2192 \u20b93,783Cr)'],
        ['CRED', '120.8x', '11.3x', '-91%', '6.9x (\u20b9394Cr \u2192 \u20b92,735Cr)'],
        ['Pine Labs', '36.8x', '11.7x', '-68%', '2.3x (\u20b91,017Cr \u2192 \u20b92,327Cr)'],
        ['Paytm', '13.1x', '10.4x', '-21%', '1.4x ($599M \u2192 $812M)'],
        ['Zerodha', '18.7x', '3.5x', '-81%', '1.9x (\u20b94,694Cr \u2192 \u20b98,847Cr)'],
        ['PB Fintech', '34.9x', '14.2x', '-59%', '3.5x (\u20b91,425Cr \u2192 \u20b94,977Cr)'],
    ]
)

add_heading('Multiple Compression: Global', level=2)

add_table_from_data(
    ['Company', '2022 Multiple', '2025 Multiple', 'Change', 'Revenue Growth'],
    [
        ['Stripe', '17.9x', '23.9x', '+34%', '2.1x ($2.8B \u2192 $5.8B)'],
        ['Klarna', '3.6x', '1.4x', '-61%', '1.9x ($1.85B \u2192 $3.5B)'],
        ['Revolut', '30.0x', '12.5x', '-58%', '5.5x ($1.1B \u2192 $6B)'],
        ['Checkout.com', '53.4x', '18.9x', '-65%', '3.1x ($206M \u2192 $635M)'],
        ['Plaid', '48.7x', '10.6x', '-78%', '2.1x ($275M \u2192 $575M)'],
        ['PayPal', '2.9x', '1.7x', '-41%', '1.2x ($27.5B \u2192 $33.2B)'],
    ]
)

add_para('Stripe is the sole exception \u2014 its multiple actually expanded because it finally turned profitable in 2024 and the market re-priced it as a generational company.', italic=True)

# ---- PART 2 ----
add_heading('Part 2: By Sector \u2014 What Happened Where', level=1)

add_table_from_data(
    ['Sector', 'FY22 Avg Multiple', 'FY25 Avg Multiple', 'Compression', 'Revenue CAGR'],
    [
        ['Payments', '33x (India), 30x (Global)', '17x (India), 18x (Global)', '~45-50%', '30-50%'],
        ['Lending', '45x+ (wildly varied)', '5-15x', '60-80%', '40-60%'],
        ['Wealthtech', '12x', '4-8x', '50-65%', '15-25%'],
        ['Neobanking', '30x+', '5-12x', '60-80%', '50-80%'],
        ['Infrastructure', '40x+', '13-15x', '60-70%', '30-50%'],
        ['Cross-border', '10-30x', '5-10x', '50-65%', '25-40%'],
    ]
)

add_para('Payments is the most consistent \u2014 and most fairly priced.', bold=True)
add_para('Whether India or global, payments companies have converged to a 15-20x band. Payment revenue is transaction-based, recurring, and has near-zero credit risk. The market has figured out what a payment company is worth.')

add_para('Lending got destroyed \u2014 and rightly so.', bold=True)
add_para('Lending multiples went from 40-120x to 2-15x. The market realized that lending revenue carries balance sheet risk (NPAs, write-offs) that payment revenue doesn\u2019t. CRED: 120x \u2192 11x. KreditBee: peak $690M \u2192 $180M. Klarna: $45.6B \u2192 $6.7B. Don\u2019t value a lender like a SaaS company.')

add_para('Wealthtech is cyclical \u2014 SEBI made that obvious.', bold=True)
add_para('Zerodha: 18.7x \u2192 3.5x. Not because the company got worse, but because SEBI\u2019s F&O regulations hit brokerage revenue by ~40%. The market now correctly treats brokerage income as cyclical, not recurring.')

add_para('Infrastructure quietly won.', bold=True)
add_para('Perfios (44x \u2192 14.5x), Zeta (18x \u2192 ~14x), Plaid (49x \u2192 10.6x) \u2014 all compressed, but all profitable or approaching. They trade at 13-15x, which is fair for B2B SaaS with sticky enterprise contracts. Least drama, best risk-adjusted returns.')

# ---- PART 3 ----
add_heading('Part 3: India Deep Dive \u2014 By Sector', level=1)

add_heading('India Payments', level=2)
add_table_from_data(
    ['Company', 'FY22 Rev', 'FY25 Rev', 'Growth', 'FY22 Mult', 'FY25 Mult', 'Profitable?'],
    [
        ['PhonePe', '\u20b91,646Cr', '\u20b97,631Cr', '4.6x', '25.1x', '16.7x', 'No'],
        ['Razorpay', '\u20b91,481Cr', '\u20b93,783Cr', '2.6x', '39.1x', '20.7x', 'Operationally'],
        ['Pine Labs', '\u20b91,017Cr', '\u20b92,327Cr', '2.3x', '36.8x', '11.7x', 'Yes (post-IPO)'],
        ['Juspay', '\u2014', '\u20b9540Cr', '\u2014', '\u2014', '18.8x', 'Yes'],
        ['BharatPe', '\u20b9457Cr', '\u20b91,667Cr', '3.6x', '46.7x', '14.4x', 'Approaching'],
        ['CRED', '\u20b9394Cr', '\u20b92,735Cr', '6.9x', '120.8x', '11.3x', 'No'],
        ['Paytm', '\u20b94,974Cr', '\u20b96,900Cr', '1.4x', '13.1x', '10.4x', 'No'],
    ]
)

add_para('CRED\u2019s story is the most dramatic in Indian fintech. Revenue grew 6.9x in 3 years \u2014 genuinely impressive. But its multiple collapsed 91% and valuation was marked down 43% to $3.64B. The clearest example of \u201crevenue catching up to valuation.\u201d')
add_para('Paytm is the cautionary tale. Slowest revenue growth (1.4x in 3 years), compounded by RBI Payments Bank action. Revenue fell 31% in FY25. Yet at ~10x, it\u2019s now the cheapest payments company in India.')

add_heading('India Lending', level=2)
add_table_from_data(
    ['Company', 'FY22 Rev', 'FY25 Rev', 'Growth', 'FY25 Multiple', 'Profitable?'],
    [
        ['Bajaj Finance', '\u20b931,641Cr', '\u20b969,709Cr', '2.2x', '9.2x', 'Yes (always)'],
        ['MoneyView', '~\u20b9400Cr*', '\u20b92,339Cr', '~5.8x', '~5-6x*', 'Yes (since FY22)'],
        ['KreditBee', '\u2014', '\u20b92,712Cr', '\u2014', '2.2x', 'Yes'],
        ['Fibe', '\u20b9270Cr', '\u20b91,228Cr', '4.5x', '4.2x', 'Yes'],
        ['Snapmint', '\u2014', '\u20b9159Cr', '\u2014', '10.4x', 'Yes'],
    ]
)
add_para('*MoneyView estimate based on $1.2B valuation and ~$280M revenue', italic=True, size=9)
add_para('MoneyView is the IPO to watch. \u20b92,339Cr revenue, profitable since FY22, DRHP filed March 2026, targeting $1.8-2.2B. At ~5-6x revenue, priced in line with global lending peers (SoFi at 7x, Affirm at 5.8x).', bold=True)

add_heading('India Wealthtech', level=2)
add_table_from_data(
    ['Company', 'FY22 Rev', 'FY25 Rev', 'Growth', 'FY25 Multiple', 'Profitable?'],
    [
        ['Zerodha', '\u20b94,694Cr', '\u20b98,847Cr', '1.9x', '3.5x', 'Yes'],
        ['Groww', '\u2014', '\u20b93,902Cr', '\u2014', '19.4x', 'Yes'],
        ['Angel One', '\u20b92,292Cr', '\u20b95,239Cr', '2.3x', '4.2x', 'Yes'],
        ['5paisa', '\u20b9298Cr', '\u20b9360Cr', '1.2x', '2.9x', 'Yes'],
    ]
)
add_para('Every wealthtech company is profitable. Zerodha has 56% margins and \u20b922,679Cr in cash. Yet it trades at 3.5x \u2014 because SEBI\u2019s F&O rules made revenue cyclical. Groww at 19.4x is the IPO premium exception.')

add_heading('India Infrastructure', level=2)
add_table_from_data(
    ['Company', 'FY22 Rev', 'FY25 Rev', 'Growth', 'FY25 Multiple', 'Profitable?'],
    [
        ['Perfios', '\u20b9136Cr', '\u20b9709Cr', '5.2x', '14.5x', 'Yes'],
        ['Zeta', '\u20b9615Cr', '~\u20b9893Cr*', '1.5x', '~14x', 'Yes'],
        ['Finbox', '\u2014', '\u20b979Cr', '\u2014', '18.3x', 'No'],
    ]
)
add_para('Perfios is quietly the best fintech story in India. Revenue 5.2x, profitable since FY23, profit surged 819% in FY24, IPO planned at ~$2B. No consumer risk, no credit risk, sticky enterprise contracts.', bold=True)

# ---- PART 4 ----
add_heading('Part 4: Global Deep Dive \u2014 By Sector', level=1)

add_heading('Global Payments', level=2)
add_table_from_data(
    ['Company', '2022 Rev', '2025 Rev', 'Growth', '2025 Multiple', 'Profitable?'],
    [
        ['Stripe', '$2.8B', '$5.8B', '2.1x', '23.9x', 'Yes'],
        ['Adyen', '$1.96B', '$2.37B', '1.2x', '19.4x', 'Yes'],
        ['Checkout.com', '$206M', '$635M', '3.1x', '18.9x', 'Approaching'],
        ['PayPal', '$27.5B', '$33.2B', '1.2x', '1.7x', 'Yes'],
        ['Block', '$17.5B', '$24B', '1.4x', '1.3x', 'Yes'],
        ['Rapyd', '$200M', '$1.1B', '5.5x', '4.1x', 'Yes'],
    ]
)
add_para('Two tiers: High-growth infra (Stripe, Adyen, Checkout.com) at 19-24x. Mature platforms (PayPal, Block) at 1-2x. Once growth slows below 15%, you\u2019re valued like a utility.')

add_heading('Global Neobanking', level=2)
add_table_from_data(
    ['Company', '2022 Rev', '2025 Rev', 'Growth', '2025 Multiple', 'Profitable?'],
    [
        ['Revolut', '$1.1B', '$6B', '5.5x', '12.5x', 'Yes'],
        ['Nubank', '\u2014', '$14.8B', '\u2014', '3.4x', 'Yes'],
        ['Klarna', '$1.85B', '$3.5B', '1.9x', '1.4x', 'No (post-IPO crash)'],
        ['Chime', '\u2014', '$2.1B', '\u2014', '8.7x', 'Yes'],
        ['Monzo', '\u2014', '$1.56B', '\u2014', '3.8x', 'Yes'],
    ]
)
add_para('Revolut is the global neobank winner. $6B revenue, $1.4B profit, 65M customers. Klarna IPO\u2019d at $15B and crashed 55%+. Difference: Revolut diversified; Klarna stayed BNPL (which is really just lending).')

add_heading('Global Lending', level=2)
add_table_from_data(
    ['Company', '2025 Rev', '2025 Multiple', 'Profitable?'],
    [
        ['SoFi', '$3.6B', '7.0x', 'Yes'],
        ['Affirm', '$3.2B', '5.8x', 'No'],
        ['Upstart', '$1B', '4.5x', 'Yes (first time)'],
    ]
)
add_para('Global lending multiples: 4.5-7x. This is the benchmark Indian lenders will be measured against at IPO.')

# ---- PART 5 ----
add_heading('Part 5: The Core Thesis \u2014 What Actually Happened', level=1)

add_heading('Did valuations, revenue, and multiples move together?', level=2)
add_para('No. They moved in opposite directions.', bold=True)
add_para('Revenue: +150% to +400%. Valuation: -20% to +30%. Multiples: -50% to -90%.')
add_para('Revenue grew massively. Valuations stayed roughly flat. Multiples collapsed because the denominator (revenue) grew much faster than the numerator (valuation). This is healthy \u2014 the market is normalizing.')

add_heading('Was valuation decided first, with VCs hoping revenue would catch up?', level=2)
add_para('Yes. This is exactly what happened.', bold=True)
add_para('In 2021-22, the playbook was: (1) VC sets valuation based on TAM story and growth rate. (2) Company gets valued at 30-120x revenue. (3) The implicit bet: \u201cRevenue will 5-10x in 3 years, so the multiple will look reasonable.\u201d')

add_para('For some, it worked:', bold=True)
add_table_from_data(
    ['Company', 'FY22 Valuation', 'FY22 Multiple', 'FY25 Multiple', 'Verdict'],
    [
        ['CRED', '$6.4B', '120.8x', '11.3x', 'Revenue caught up, but valuation got cut anyway'],
        ['Revolut', '$33B', '30x', '12.5x', 'Revenue caught up AND valuation grew'],
        ['Perfios', '$800M', '44.4x', '14.5x', 'Revenue caught up, valuation grew 50%'],
    ]
)

add_para('For others, revenue never caught up:', bold=True)
add_table_from_data(
    ['Company', 'FY22 Valuation', 'FY22 Multiple', 'Verdict'],
    [
        ['Plaid', '$13.4B', '48.7x', 'Revenue grew only 2x; valuation cut 54%'],
        ['KreditBee', '$690M', 'Unavailable', 'Marked down 74% before recovering'],
        ['Checkout.com', '$40B\u2192$11B', '53.4x', 'Revenue grew 3x but from tiny base; valued at $12B'],
    ]
)

add_heading('The PhonePe case study', level=2)
add_table_from_data(
    ['Year', 'Valuation', 'Revenue', 'Multiple'],
    [
        ['FY22', '$5.5B', '$219M', '25.1x'],
        ['FY23', '$12B (Series A)', '$355M', '33.8x'],
        ['FY24', '$14.5B (secondary)', '$610M', '23.8x'],
        ['FY25', '$15B (DRHP filed)', '$898M', '16.7x'],
        ['IPO target (2026)', '$9-10.5B', '~$1.1-1.2B est', '~8-9x'],
    ]
)
add_para('Valuation went up 3x from FY22 to FY24, then got cut 35% for the IPO. Revenue went up 5x. The IPO multiple of ~8-9x is less than half the FY23 peak of 33.8x.', bold=True)
add_para('Why? Because now there are public comparables.')

add_heading('MoneyView: the rational IPO', level=2)
add_table_from_data(
    ['Metric', 'Value'],
    [
        ['FY25 Revenue', '\u20b92,339Cr (~$282M)'],
        ['Profitable since', 'FY22'],
        ['FY25 Profit', '\u20b9240Cr'],
        ['IPO target valuation', '$1.8-2.2B'],
        ['Implied multiple', '6-8x'],
    ]
)
add_para('MoneyView is pricing itself like a global lending company. SoFi trades at 7x. Affirm at 5.8x. This is rational.')

add_heading('Is the IPO markdown because public comparables now exist?', level=2)
add_para('Yes \u2014 this is arguably the single biggest driver of the rerating.', bold=True)
add_para('When Paytm IPO\u2019d in November 2021, there were no listed Indian fintech peers to compare against. Investors used global comps but applied an \u201cIndia growth premium.\u201d Paytm listed at ~$20B \u2014 the market said \u201ctoo expensive\u201d and the stock fell 65%.')
add_para('Now when PhonePe goes public, the market has: Paytm at 10x, Pine Labs at 11.7x, Bajaj Finance at 9.2x, Groww at 19.4x. PhonePe at $15B would be 16.7x \u2014 higher than every listed Indian fintech. The market will push it down to $9-10B (8-9x).')
add_para('In the private market, valuation is a negotiation between a founder and a VC. In the public market, valuation is a function of revenue, profit, and comparables. The Indian fintech market is transitioning from the first to the second.', bold=True)

# ---- PART 6 ----
add_heading('Part 6: Revenue-Multiple Divergence by Sector', level=1)

add_table_from_data(
    ['Sector', 'Revenue CAGR', 'Valuation Change', 'Multiple Change', 'Translation'],
    [
        ['India Payments', '40-60%', 'Flat to +20%', '-40 to -50%', 'Revenue grew, valuations held'],
        ['India Lending', '40-70%', '-30 to flat', '-60 to -80%', 'Revenue grew, valuations fell'],
        ['India Wealthtech', '15-25%', '-20 to flat', '-50 to -65%', 'Slow growth + SEBI impact'],
        ['Global Neobanking', '50-80%', '+30 to +127%', '-40 to -60%', 'Revenue exploded from tiny bases'],
        ['Global Payments (mature)', '5-10%', '-20 to flat', '-20 to -40%', 'Slow growth = value compression'],
    ]
)

add_para('Exceptions where multiples expanded:', bold=True)
add_para('\u2022 Stripe (17.9x \u2192 23.9x): Turned profitable + $140B valuation')
add_para('\u2022 Groww (\u2014 \u2192 19.4x): Fresh IPO premium')
add_para('\u2022 Futu Holdings (5.3x \u2192 8.2x): 80% profit growth; global expansion working')

# ---- PART 7 ----
add_heading('Part 7: Profitability \u2014 The New Sorting Hat', level=1)

add_table_from_data(
    ['Status', 'India Companies', 'Global Companies'],
    [
        ['Always profitable', 'Zerodha, Bajaj Finance, MoneyView, Fibe', 'Adyen, PayPal'],
        ['Turned profitable (FY23-25)', 'Perfios, Zeta, Juspay, KreditBee, Groww, Pine Labs, PB Fintech, Snapmint', 'Stripe, Revolut, Chime, SoFi, Upstart, Monzo'],
        ['Approaching', 'Razorpay, BharatPe', 'Checkout.com'],
        ['Still unprofitable', 'PhonePe, CRED, Slice, Jupiter, Paytm', 'Affirm, nCino'],
    ]
)

add_para('Newly profitable companies got valuation bumps: Juspay +140%, Perfios +50%, Razorpay +23%, Revolut +127%. Still unprofitable companies got marked down: CRED -43%, Plaid -54%, Klarna crashed post-IPO.', bold=True)
add_para('Profitability isn\u2019t a nice-to-have anymore. It\u2019s table stakes for valuation growth.')

# ---- PART 8 ----
add_heading('Part 8: Assumptions & Caveats', level=1)

caveats = [
    ('Revenue definitions vary.', 'Stripe reports \u201cnet revenue\u201d (~$5.8B) vs \u201cgross revenue\u201d (~$19.4B). Payment companies\u2019 \u201crevenue\u201d can mean very different things.'),
    ('Private valuations are point-in-time.', 'CRED was \u201cworth $6.4B\u201d for 3 years until the 2025 down round repriced it to $3.64B.'),
    ('INR/USD conversions.', 'Approximate rates (\u20b983-85 per $1). Currency movements add noise.'),
    ('Carry-forward valuations.', 'Razorpay was \u201cworth $7.5B\u201d from 2022-2024 simply because no new round happened.'),
    ('FY vs CY mismatch.', 'Indian companies report April-March. Global companies mostly January-December.'),
    ('Selection bias.', 'Hundreds of smaller fintechs that shut down aren\u2019t captured. Survivorship bias.'),
    ('ESOP costs distort profitability.', 'PhonePe claims profitability before ESOP costs. Razorpay had \u20b91,209Cr in one-time costs in FY25.'),
]

for i, (title, desc) in enumerate(caveats):
    p = doc.add_paragraph()
    run = p.add_run(f'{i+1}. {title} ')
    run.bold = True
    p.add_run(desc)

# ---- PART 9 ----
add_heading('Part 9: What This All Means', level=1)
add_heading('The Four Laws of Fintech Valuation (2025 Edition)', level=2)

laws = [
    ('Law 1: Revenue multiples converge to sector medians.', 'No matter how high a private round valued you, the public market will price you like your peers. Payments: 10-20x. Lending: 3-8x. Wealthtech: 3-8x. Infrastructure: 12-15x.'),
    ('Law 2: Valuation is set by VCs; multiple is set by the market.', 'In a private round, a VC and a founder agree on a number. When the company goes public, the market sets the multiple, and the valuation is a consequence.'),
    ('Law 3: The \u201cgrowth premium\u201d has a half-life.', 'In 2022, growing 80% YoY got you 30-40x. In 2025, it gets you 15-20x. The premium halved because (a) there are now public comps, and (b) interest rates made future cash flows worth less.'),
    ('Law 4: Profitability creates a valuation floor; losses create a ceiling.', 'Profitable companies sustain multiples in downturns. Unprofitable companies face a ceiling that only breaks when they turn profitable.'),
]

for title, desc in laws:
    p = doc.add_paragraph()
    run = p.add_run(title + ' ')
    run.bold = True
    p.add_run(desc)

add_heading('The Bottom Line', level=2)
add_para('The Indian fintech market in 2022 was priced by storytellers. In 2025, it\u2019s priced by accountants. That\u2019s not a fall from grace \u2014 it\u2019s a step toward maturity.', bold=True)
add_para('For the soon-to-IPO cohort (PhonePe, MoneyView, Razorpay, Perfios), the message is clear: your IPO price won\u2019t be your last private round price. It\u2019ll be what the public market says a company with your revenue, growth rate, and profitability profile is worth \u2014 compared to every other company already listed.')
add_para('And for the first time, there are enough listed Indian fintechs to make that comparison meaningful.')

doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Data sourced from: MCA filings (Entrackr, Inc42, YourStory), company annual reports, NSE/BSE market data, Screener.in, Sacra, StockAnalysis, Crunchbase, TechCrunch, Bloomberg. All figures as of March 2026.')
run.italic = True
run.font.size = Pt(9)

p = doc.add_paragraph()
run = p.add_run('The Painted Stork is a blog about fintech, capital markets, and technology in India.')
run.italic = True
run.font.size = Pt(9)

# ---- APPENDIX: FY22 vs FY25 Scorecard ----
add_heading('Appendix: FY22 vs FY25 Scorecard — India\'s Top 7 Fintechs', level=1)

add_para('A side-by-side snapshot of India\'s most-watched fintechs — how their valuations, revenue, and multiples shifted over three years.', italic=True)

add_table_from_data(
    ['Company', 'FY22 Val ($B)', 'FY25 Val ($B)', 'Val Change',
     'FY22 Rev (\u20b9Cr)', 'FY25 Rev (\u20b9Cr)', 'Rev Growth',
     'FY22 Mult', 'FY25 Mult', 'Mult Change'],
    [
        ['PhonePe', '5.5', '15.0', '+173%', '1,646', '7,631', '+363%', '25.1x', '16.7x', '-33%'],
        ['Razorpay', '7.5', '9.2', '+23%', '1,481', '3,783', '+155%', '39.1x', '20.7x', '-47%'],
        ['CRED', '6.4', '3.64', '-43%', '394', '2,735', '+594%', '120.8x', '11.3x', '-91%'],
        ['Pine Labs', '5.0', '3.2', '-36%', '1,017', '2,327', '+129%', '36.8x', '11.7x', '-68%'],
        ['Paytm', '7.84', '8.41', '+7%', '4,974', '6,900', '+39%', '13.1x', '10.4x', '-21%'],
        ['Zerodha', '10.5', '3.6', '-66%', '4,694', '8,847', '+88%', '18.7x', '3.5x', '-81%'],
        ['PB Fintech', '6.0', '8.3', '+38%', '1,425', '4,977', '+249%', '34.9x', '14.2x', '-59%'],
    ]
)

add_para('Key takeaways:', bold=True)
add_para('\u2022 Every single company saw multiple compression \u2014 ranging from -21% (Paytm) to -91% (CRED)')
add_para('\u2022 Revenue grew across the board \u2014 CRED (+594%) and PhonePe (+363%) led the pack')
add_para('\u2022 But valuations diverged: PhonePe +173% vs Zerodha -66% vs CRED -43%')
add_para('\u2022 The pattern is clear: revenue grew much faster than valuations, so multiples collapsed')
add_para('\u2022 Average multiple compression across these 7: -58%. Average revenue growth: +231%.')
add_para('')
add_para('This is not a crisis \u2014 it\'s a market that finally learned to read a P&L.', bold=True)

# ---- APPENDIX 2: What Drives Valuation Multiples ----
add_heading('Appendix: What Actually Drives Valuation Multiples?', level=1)

add_para('We tested each potential driver \u2014 revenue growth, profitability, revenue size, sector, IPO recency \u2014 against actual multiples for India\u2019s top fintechs and their global peers. The results are counterintuitive.', italic=True)

# --- Driver 1: Revenue Growth Rate ---
add_heading('Driver 1: Revenue Growth Rate \u2014 The Primary Driver', level=2)

add_table_from_data(
    ['Growth Band', 'India Examples', 'India Avg Multiple', 'Global Examples', 'Global Avg Multiple'],
    [
        ['>200%', 'CRED, PhonePe, PB Fintech', '14.1x', 'Revolut, Checkout.com', '15.7x'],
        ['100-200%', 'Razorpay, Pine Labs', '16.2x', 'Stripe, Plaid', '17.3x'],
        ['<100%', 'Paytm, Zerodha', '7.0x', 'PayPal, Klarna', '1.6x'],
    ]
)

add_para('Sub-100% growth = massive discount. True in both India and global. But not linear \u2014 594% growth (CRED) doesn\u2019t get a higher multiple than 155% (Razorpay).', bold=True)

# --- Driver 2: Profitability Alone ---
add_heading('Driver 2: Profitability Alone \u2014 Surprisingly Weak', level=2)

add_table_from_data(
    ['Status', 'India Avg Multiple', 'Global Avg Multiple'],
    [
        ['Profitable', '12.4x (Zerodha, PB Fintech, Pine Labs, Groww)', '9.5x (Stripe, Revolut, PayPal)'],
        ['Unprofitable', '12.8x (PhonePe, CRED, Paytm)', '10.3x (Checkout.com, Plaid, Klarna)'],
    ]
)

add_para('Almost no difference. Profitable \u2260 premium. Profitability alone is not enough.', bold=True)

# --- Driver 3: Revenue Size ---
add_heading('Driver 3: Revenue Size \u2014 Bigger Is NOT Better', level=2)

add_table_from_data(
    ['Revenue Band', 'India Examples', 'India Avg Multiple', 'Global Examples', 'Global Avg Multiple'],
    [
        ['>$500M', 'PhonePe, Paytm, Zerodha', '10.2x', 'Stripe, Revolut, PayPal, Klarna', '9.9x'],
        ['$200-500M', 'Razorpay, CRED, PB Fintech, Groww', '16.3x', 'Checkout.com, Plaid', '14.8x'],
        ['<$200M', 'Pine Labs', '11.7x', '\u2014', '\u2014'],
    ]
)

add_para('Counterintuitive: mid-size companies get HIGHER multiples than large ones. Mid-size = still in growth phase. Large = growth slowing.', bold=True)

# --- Driver 4: The Real Driver ---
add_heading('Driver 4: Growth + Profitability Combined \u2014 The Real Driver', level=2)

add_table_from_data(
    ['Combination', 'India Examples', 'India Multiple', 'Global Examples', 'Global Multiple'],
    [
        ['High growth + profitable', 'PB Fintech, Groww', '16.8x', 'Stripe, Revolut', '18.2x'],
        ['High growth + unprofitable', 'PhonePe, CRED', '14.0x', 'Checkout.com, Plaid', '14.8x'],
        ['Low growth + profitable', 'Zerodha, Pine Labs', '7.6x', 'PayPal', '1.7x'],
        ['Low growth + unprofitable', 'Paytm', '10.4x', 'Klarna', '1.4x'],
    ]
)

add_para('THIS is the real driver. Growth + profitability together = highest premium. Consistent across India and global.', bold=True)

# --- Final Ranking ---
add_heading('The Valuation Driver Ranking', level=2)

add_table_from_data(
    ['Rank', 'Driver', 'Impact', 'Evidence'],
    [
        ['1', 'Revenue growth rate', 'Primary driver', 'Sub-100% growth = 50-80% discount vs high-growth peers. True in both India and global.'],
        ['2', 'Growth + Profitability combo', 'Multiplier effect', 'Companies with both get 16-18x. Missing either drops to 10-14x. Missing both = 1-10x.'],
        ['3', 'Sector', 'Sets the band', 'Payments: 10-24x. Lending/BNPL: 1-10x. Wealthtech: 3-19x. Infra: 10-19x.'],
        ['4', 'IPO recency', 'Temporary boost', 'Groww (19.4x) vs Zerodha (3.5x). Fresh IPOs trade 30-50% above fair value. Fades in 12-18 months.'],
        ['5', 'Profitability alone', 'Tiebreaker only', 'Doesn\u2019t matter unless growth has slowed. Zerodha is India\u2019s most profitable fintech \u2014 lowest multiple.'],
        ['6', 'Revenue size (absolute)', 'Negative correlation', 'Larger revenue = lower multiple because growth decelerates. $200-500M sweet spot gets best multiples.'],
    ]
)

add_heading('The Simplified Formula', level=2)

add_para('India:  Multiple \u2248 Growth Rate \u00d7 Sector Band \u00d7 (1.2 if profitable) \u00d7 (1.3 if fresh IPO)', bold=True)
add_para('Global: Multiple \u2248 Growth Rate \u00d7 Sector Band \u00d7 (1.3 if profitable) \u00d7 (0.5 if lending/BNPL)', bold=True)

add_para('')
add_para('The single biggest insight: Profitability matters more globally than in India. Klarna at $3.5B revenue and unprofitable = 1.4x. Revolut at $6B revenue and profitable = 12.5x. In India, the market still gives unprofitable high-growers (PhonePe) a pass \u2014 but that will change as more fintechs list and public comps tighten the range.', bold=True)

# Save
output_path = '/Users/ambikapande/Desktop/claude-projects/fintech-ipo-tracker/The-Great-Fintech-Rerating.docx'
doc.save(output_path)
print(f'Saved to {output_path}')
