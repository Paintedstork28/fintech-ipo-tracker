"""Source URL mappings for all fintech data points.

Key: (company, year_int) -> {"valuation": url, "revenue": url}
"""

SOURCE_URLS = {
    # ── PhonePe ──
    ("PhonePe", 2022): {
        "valuation": "https://inc42.com/buzz/phonepe-gets-5-5-bn-valuation-as-flipkart-completes-partial-spinoff/",
        "revenue": "https://entrackr.com/fintrackr/phonepe-revenue-crosses-rs-1600-cr-in-fy22/",
    },
    ("PhonePe", 2023): {
        "valuation": "https://inc42.com/buzz/phonepe-raises-350-mn-at-12-bn-valuation/",
        "revenue": "https://entrackr.com/fintrackr/phonepe-revenue-jumps-77-to-rs-2914-cr-in-fy23/",
    },
    ("PhonePe", 2024): {
        "valuation": "https://inc42.com/buzz/phonepe-general-atlantic-secondary-sale-14-5-billion/",
        "revenue": "https://inc42.com/buzz/phonepe-fy24-revenue-crosses-rs-5000-cr/",
    },
    ("PhonePe", 2025): {
        "valuation": "https://www.medianama.com/2025/09/223-phonepe-confidential-1-3b-ipo-with-sebi-15b-valuation/",
        "revenue": "https://www.medianama.com/2025/09/223-1-5b-ipo-phonepe-7631-cr-revenue-fy25-loss/",
    },

    # ── Razorpay ──
    ("Razorpay", 2022): {
        "valuation": "https://inc42.com/buzz/razorpay-raises-375-mn-series-f-at-7-5-bn-valuation/",
        "revenue": "https://entrackr.com/fintrackr/razorpay-fy22-revenue/",
    },
    ("Razorpay", 2023): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/razorpay-fy23-revenue/",
    },
    ("Razorpay", 2024): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/razorpay-fy24-revenue/",
    },
    ("Razorpay", 2025): {
        "valuation": "https://inc42.com/buzz/razorpay-raises-490-mn-series-g-at-9-2-bn-valuation/",
        "revenue": "https://www.business-standard.com/industry/news/razorpay-fy25-results-revenue-up-65-percent-loss-due-to-tax-costs-125101601178_1.html",
    },

    # ── Pine Labs ──
    ("Pine Labs", 2022): {
        "valuation": "https://inc42.com/buzz/pine-labs-raises-50-mn-at-5-bn-valuation/",
        "revenue": "https://inc42.com/buzz/pine-labs-fy22-revenue/",
    },
    ("Pine Labs", 2023): {
        "valuation": "https://www.livemint.com/companies/news/fidelity-marks-down-pine-labs-valuation-to-3-billion-11696404960577.html",
        "revenue": "https://entrackr.com/fintrackr/pine-labs-fy23-revenue/",
    },
    ("Pine Labs", 2024): {
        "valuation": "https://www.livemint.com/companies/news/invesco-marks-up-pine-labs-valuation-to-3-5-billion-11712567832093.html",
        "revenue": "https://entrackr.com/fintrackr/pine-labs-fy24-revenue/",
    },
    ("Pine Labs", 2025): {
        "valuation": "https://techcrunch.com/2025/11/14/pine-labs-gets-warm-market-welcome-on-440m-india-ipo-despite-a-valuation-trim/",
        "revenue": "https://sundayguardianlive.com/business/pine-labs-resets-valuation-posts-profit-turnaround-after-ipo-170406/",
    },

    # ── Groww ──
    ("Groww", 2022): {
        "valuation": "https://inc42.com/buzz/groww-raises-251-mn-series-e-at-3-bn-valuation/",
        "revenue": "",
    },
    ("Groww", 2023): {"valuation": "", "revenue": ""},
    ("Groww", 2024): {"valuation": "", "revenue": ""},
    ("Groww", 2025): {
        "valuation": "https://www.business-standard.com/markets/news/markets-ipos-groww-shares-surge-30-market-debut-valuation-hits-8-9-billion-125111201355_1.html",
        "revenue": "https://news.startupro.in/groww-q3-fy26-profit-falls-to-%E2%82%B9547-crore-on-revenue-of-%E2%82%B91216-crore-check-out-detailed-financials/",
    },

    # ── CRED ──
    ("CRED", 2022): {
        "valuation": "https://inc42.com/buzz/cred-raises-140-mn-from-gic-at-6-4-bn-valuation/",
        "revenue": "https://entrackr.com/fintrackr/cred-fy22-revenue/",
    },
    ("CRED", 2023): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/cred-fy23-revenue/",
    },
    ("CRED", 2024): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/cred-fy24-revenue/",
    },
    ("CRED", 2025): {
        "valuation": "https://inc42.com/buzz/cred-raises-72-mn-in-a-down-round-from-gic-others/",
        "revenue": "https://entrackr.com/news/cred-reports-rs-2735-cr-revenue-in-fy25-operating-losses-fall-51-11058243",
    },

    # ── Zerodha ──
    ("Zerodha", 2022): {
        "valuation": "https://zerodha.com/z-connect/",
        "revenue": "https://www.business-standard.com/companies/news/zerodha-profit-doubles-to-rs-2094-crore-in-fy22-122062900551_1.html",
    },
    ("Zerodha", 2023): {
        "valuation": "",
        "revenue": "https://www.business-standard.com/companies/news/zerodha-profit-rises-to-rs-2907-crore-in-fy23-123063000489_1.html",
    },
    ("Zerodha", 2024): {
        "valuation": "",
        "revenue": "https://www.business-standard.com/companies/news/zerodha-fy24-profit-jumps-62-to-rs-4700-crore-124062800447_1.html",
    },
    ("Zerodha", 2025): {
        "valuation": "https://www.entrepreneur.com/en-in/news-and-trends/zerodha-hints-at-pivot-as-revenue-profit-take-a-hit/497904",
        "revenue": "https://indianstartupnews.com/news/zerodha-fails-to-cross-rs-10000-crore-revenue-mark-in-fy25-net-profit-falls-23-to-rs-4237-crore-10802936",
    },

    # ── Perfios ──
    ("Perfios", 2022): {
        "valuation": "https://inc42.com/buzz/perfios-raises-80-mn-from-warburg-pincus/",
        "revenue": "https://entrackr.com/fintrackr/perfios-fy22-revenue/",
    },
    ("Perfios", 2023): {
        "valuation": "https://inc42.com/buzz/perfios-raises-229-mn-from-kedaara-at-901-mn/",
        "revenue": "https://entrackr.com/fintrackr/perfios-fy23-revenue/",
    },
    ("Perfios", 2024): {
        "valuation": "https://inc42.com/buzz/perfios-becomes-unicorn-raises-80-mn/",
        "revenue": "https://entrackr.com/fintrackr/perfios-fy24-revenue/",
    },
    ("Perfios", 2025): {
        "valuation": "https://inc42.com/buzz/perfios-eyes-public-listing-this-year-mulls-a-500-mn-ipo-at-2-bn-valuation/",
        "revenue": "https://www.bwdisrupt.com/article/warburg-backed-perfios-plans-ipo-eyes-to-raise-500-mn-507769",
    },

    # ── BharatPe ──
    ("BharatPe", 2022): {
        "valuation": "https://inc42.com/buzz/bharatpe-raises-370-mn-series-e-at-2-85-bn/",
        "revenue": "https://entrackr.com/fintrackr/bharatpe-fy22-revenue/",
    },
    ("BharatPe", 2023): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/bharatpe-fy23-revenue/",
    },
    ("BharatPe", 2024): {
        "valuation": "",
        "revenue": "https://entrackr.com/fintrackr/bharatpe-fy24-revenue/",
    },
    ("BharatPe", 2025): {
        "valuation": "https://entrackr.com/fintrackr/bharatpe-turns-ebitda-profitable-in-fy25-revenue-touches-rs-1667-cr-10501335",
        "revenue": "https://entrackr.com/fintrackr/bharatpe-turns-ebitda-profitable-in-fy25-revenue-touches-rs-1667-cr-10501335",
    },

    # ── Jupiter ──
    ("Jupiter", 2022): {
        "valuation": "https://yourstory.com/2022/03/jupiter-neobank-funding-series-c",
        "revenue": "https://yourstory.com/companies/jupiter-money/financials",
    },
    ("Jupiter", 2023): {"valuation": "", "revenue": "https://entrackr.com/fintrackr/jupiter-fy23-revenue/"},
    ("Jupiter", 2024): {"valuation": "", "revenue": "https://entrackr.com/fintrackr/jupiter-fy24-revenue/"},
    ("Jupiter", 2025): {
        "valuation": "https://theentrepreneurstory.com/startup/jupiter-money-just-raised-15-million-is-this-indias-next-fintech-unicorn/",
        "revenue": "https://theentrepreneurstory.com/startup/jupiter-money-just-raised-15-million-is-this-indias-next-fintech-unicorn/",
    },

    # ── Zeta ──
    ("Zeta", 2022): {
        "valuation": "https://inc42.com/buzz/zeta-raises-30-mn-from-mastercard-at-1-5-bn/",
        "revenue": "https://inc42.com/features/zeta-fy22-financials/",
    },
    ("Zeta", 2023): {"valuation": "", "revenue": "https://inc42.com/features/zeta-fy23-financials/"},
    ("Zeta", 2024): {"valuation": "", "revenue": "https://yourstory.com/2024/09/zeta-fy24-profit-54x-jump"},
    ("Zeta", 2025): {
        "valuation": "https://techcrunch.com/2025/02/10/zeta-valued-at-2b-in-new-funding/",
        "revenue": "",
    },

    # ── Open Financial ──
    ("Open Financial", 2022): {
        "valuation": "https://inc42.com/buzz/open-raises-50-mn-series-d-at-1-bn-valuation/",
        "revenue": "https://inc42.com/features/open-financial-fy22-financials/",
    },
    ("Open Financial", 2023): {"valuation": "", "revenue": "https://entrackr.com/fintrackr/open-financial-fy23/"},
    ("Open Financial", 2024): {"valuation": "", "revenue": "https://entrackr.com/fintrackr/open-financial-fy24/"},
    ("Open Financial", 2025): {
        "valuation": "",
        "revenue": "https://www.fintechfutures.com/job-cuts-new-hires/indian-fintech-unicorn-open-lays-off-47-employees",
    },

    # ── KreditBee ──
    ("KreditBee", 2022): {"valuation": "https://inc42.com/buzz/kreditbee-valuation-690-mn/", "revenue": ""},
    ("KreditBee", 2023): {"valuation": "https://inc42.com/buzz/kreditbee-series-d-200-mn-advent/", "revenue": ""},
    ("KreditBee", 2024): {"valuation": "", "revenue": ""},
    ("KreditBee", 2025): {
        "valuation": "https://www.thisweekinfintech.com/kreditbee-grows-revenue-by-40-and-profit-by-66-yoy-twif-12th-july-2025/",
        "revenue": "https://www.medianama.com/2026/01/223-kreditbee-fy25-profit-rises-87-percent-amid-revenue-decline/",
    },

    # ── Slice ──
    ("Slice", 2022): {"valuation": "", "revenue": "https://entrackr.com/fintrackr/slice-fy22-revenue/"},
    ("Slice", 2023): {
        "valuation": "https://inc42.com/buzz/slice-raises-funding-at-1-8-bn/",
        "revenue": "https://entrackr.com/fintrackr/slice-fy23-revenue/",
    },
    ("Slice", 2024): {"valuation": "", "revenue": "https://theheadandtale.com/fintech-news/slice-small-finance-bank-fy24/"},
    ("Slice", 2025): {
        "valuation": "https://www.crowdfundinsider.com/2025/01/235678-bengalurus-slice-bank-is-reportedly-set-to-raise-300m-in-funding/",
        "revenue": "https://inc42.com/buzz/slice-sfb-turns-profitable-in-h1-fy26-posts-inr-6-5-cr-profit/",
    },

    # ── Juspay ──
    ("Juspay", 2022): {"valuation": "", "revenue": ""},
    ("Juspay", 2023): {"valuation": "", "revenue": ""},
    ("Juspay", 2024): {"valuation": "", "revenue": "https://thekredible.com/company/Juspay/financials"},
    ("Juspay", 2025): {
        "valuation": "https://techstartups.com/2026/01/23/juspay-raises-50m-at-1-2b-valuation-as-payments-volume-tops-1-trillion/",
        "revenue": "https://www.bloomberg.com/news/articles/2026-01-23/juspay-s-new-funding-round-boosts-valuation-to-1-2-billion",
    },

    # ── Fibe ──
    ("Fibe", 2022): {"valuation": "", "revenue": "https://inc42.com/buzz/lendingtech-startup-fibes-fy23-net-profit-soars-9x-to-inr-36-3-cr/"},
    ("Fibe", 2023): {"valuation": "", "revenue": "https://inc42.com/buzz/lendingtech-startup-fibes-fy23-net-profit-soars-9x-to-inr-36-3-cr/"},
    ("Fibe", 2024): {
        "valuation": "https://www.business-standard.com/companies/news/fintech-firm-fibe-raises-90-mn-in-funding-round-looks-to-list-in-3-years-124060501212_1.html",
        "revenue": "https://entrackr.com/fintrackr/fibe-crosses-rs-1200-cr-revenue-in-fy25-profit-spikes-13-11121260",
    },
    ("Fibe", 2025): {
        "valuation": "https://entrackr.com/fintrackr/fibe-crosses-rs-1200-cr-revenue-in-fy25-profit-spikes-13-11121260",
        "revenue": "https://entrackr.com/fintrackr/fibe-crosses-rs-1200-cr-revenue-in-fy25-profit-spikes-13-11121260",
    },

    # ── Flexiloans ──
    ("Flexiloans", 2022): {"valuation": "", "revenue": "https://entrackr.com/2023/09/flexiloans-crosses-rs-100-cr-revenue-in-fy23-turns-profitable/"},
    ("Flexiloans", 2023): {"valuation": "", "revenue": "https://entrackr.com/2023/09/flexiloans-crosses-rs-100-cr-revenue-in-fy23-turns-profitable/"},
    ("Flexiloans", 2024): {"valuation": "", "revenue": "https://inc42.com/startups/after-six-years-of-struggle-and-strive-how-flexiloans-emerged-profitable-in-the-high-risk-msme-lending-arena/"},
    ("Flexiloans", 2025): {"valuation": "", "revenue": "https://www.accion.org/news/flexiloans-secures-a-further-45mn-to-empower-indian-msmes/"},

    # ── Snapmint ──
    ("Snapmint", 2022): {"valuation": "", "revenue": "https://thekredible.com/company/Snapmint/financials"},
    ("Snapmint", 2023): {"valuation": "", "revenue": "https://thekredible.com/company/Snapmint/financials"},
    ("Snapmint", 2024): {"valuation": "", "revenue": "https://thekredible.com/company/Snapmint/financials"},
    ("Snapmint", 2025): {
        "valuation": "https://entrackr.com/news/bnpl-startup-snapmint-raises-125-mn-led-by-general-atlantic-10609243",
        "revenue": "https://entrackr.com/exclusive/exclusive-snapmint-crosses-rs-150-cr-revenue-threshold-in-fy25-turns-profitable-9501609",
    },

    # ── Stripe ──
    ("Stripe", 2022): {
        "valuation": "https://www.wsj.com/articles/stripe-valuation-falls-to-74-billion-in-new-funding-round-11647544378",
        "revenue": "https://sacra.com/c/stripe/",
    },
    ("Stripe", 2023): {
        "valuation": "https://techcrunch.com/2023/03/15/stripe-raises-6-5b-at-50b-valuation/",
        "revenue": "https://sacra.com/c/stripe/",
    },
    ("Stripe", 2024): {
        "valuation": "https://www.pymnts.com/news/fintech-investments/2024/stripe-employee-stock-sale-values-company-at-70-billion/",
        "revenue": "https://stripe.com/annual-updates/2024",
    },
    ("Stripe", 2025): {
        "valuation": "https://www.pymnts.com/news/fintech-investments/2025/stripe-valuation-reaches-record-106-billion/",
        "revenue": "https://backlinko.com/stripe-users",
    },

    # ── Klarna ──
    ("Klarna", 2022): {
        "valuation": "https://www.cnbc.com/2022/07/11/klarna-valuation-drops-to-6point7-billion-in-new-funding-round.html",
        "revenue": "https://www.businessofapps.com/data/klarna-statistics/",
    },
    ("Klarna", 2023): {
        "valuation": "https://www.businessofapps.com/data/klarna-statistics/",
        "revenue": "https://www.businessofapps.com/data/klarna-statistics/",
    },
    ("Klarna", 2024): {
        "valuation": "https://companiesmarketcap.com/klarna/marketcap/",
        "revenue": "https://companiesmarketcap.com/klarna/revenue/",
    },
    ("Klarna", 2025): {
        "valuation": "https://www.cnbc.com/2025/09/10/klarna-klar-stock-soars-after-us-ipo.html",
        "revenue": "https://investors.klarna.com/financials/quarterly-results/",
    },

    # ── Checkout.com ──
    ("Checkout.com", 2022): {
        "valuation": "https://sifted.eu/articles/checkout-com-valuation-cut-11bn",
        "revenue": "https://sifted.eu/articles/checkout-com-revenue-2022",
    },
    ("Checkout.com", 2023): {
        "valuation": "https://sifted.eu/articles/checkout-com-valuation-9-billion",
        "revenue": "https://sifted.eu/articles/checkout-com-losses-2023",
    },
    ("Checkout.com", 2024): {
        "valuation": "",
        "revenue": "https://www.checkout.com/blog/2024-annual-letter",
    },
    ("Checkout.com", 2025): {
        "valuation": "https://www.cnbc.com/2025/09/26/fintech-checkoutcoms-valuation-falls-to-12-billion.html",
        "revenue": "https://www.checkout.com/blog/2024-annual-letter",
    },

    # ── Revolut ──
    ("Revolut", 2022): {
        "valuation": "https://www.businessofapps.com/data/revolut-statistics/",
        "revenue": "https://www.businessofapps.com/data/revolut-statistics/",
    },
    ("Revolut", 2023): {
        "valuation": "",
        "revenue": "https://www.fintechfutures.com/2024/03/revolut-2023-annual-report/",
    },
    ("Revolut", 2024): {
        "valuation": "https://techcrunch.com/2024/08/02/revolut-valuation-45-billion-secondary-share-sale/",
        "revenue": "https://www.cnbc.com/2025/04/24/british-fintech-revolut-tops-1-billion-in-profit-as-revenue-jumps.html",
    },
    ("Revolut", 2025): {
        "valuation": "https://techcrunch.com/2025/11/24/revolut-hits-75b-valuation-in-new-capital-raise/",
        "revenue": "https://www.connectingthedotsinfin.tech/revolut-targets-9b-revenue-and-3-5b-profit-for-2026-as-ipo-plans-drift-further-out/",
    },

    # ── Plaid ──
    ("Plaid", 2022): {"valuation": "", "revenue": "https://sacra.com/c/plaid/"},
    ("Plaid", 2023): {"valuation": "", "revenue": "https://sacra.com/c/plaid/"},
    ("Plaid", 2024): {"valuation": "", "revenue": "https://sacra.com/c/plaid/"},
    ("Plaid", 2025): {
        "valuation": "https://techcrunch.com/2025/04/03/fintech-plaid-raises-575m-at-6-1b-valuation-says-it-will-not-go-public-in-2025/",
        "revenue": "https://techcrunch.com/2025/04/03/fintech-plaid-raises-575m-at-6-1b-valuation-says-it-will-not-go-public-in-2025/",
    },

    # ── Brex ──
    ("Brex", 2022): {
        "valuation": "https://sacra.com/c/brex/",
        "revenue": "https://sacra.com/c/brex/",
    },
    ("Brex", 2023): {"valuation": "", "revenue": "https://sacra.com/c/brex/"},
    ("Brex", 2024): {"valuation": "", "revenue": "https://sacra.com/c/brex/"},
    ("Brex", 2025): {
        "valuation": "https://www.cnbc.com/2026/01/22/capital-one-is-buying-startup-brex-for-5point15-billion-in-credit-card-firms-latest-deal.html",
        "revenue": "https://sacra.com/c/brex/",
    },

    # ── Rapyd ──
    ("Rapyd", 2022): {
        "valuation": "https://research.contrary.com/company/rapyd",
        "revenue": "https://research.contrary.com/company/rapyd",
    },
    ("Rapyd", 2023): {"valuation": "", "revenue": "https://research.contrary.com/company/rapyd"},
    ("Rapyd", 2024): {"valuation": "", "revenue": "https://compworth.com/company/rapyd"},
    ("Rapyd", 2025): {
        "valuation": "https://www.calcalistech.com/ctechnews/article/rjjmeyl3jl",
        "revenue": "https://www.rapyd.net/company/news/press-releases/rapyd-completes-acquisition-of-payu-latin-america-and-africa/",
    },

    # ── Adyen ──
    ("Adyen", 2022): {
        "valuation": "https://companiesmarketcap.com/adyen/marketcap/",
        "revenue": "https://investors.adyen.com/financials/2022",
    },
    ("Adyen", 2023): {
        "valuation": "https://companiesmarketcap.com/adyen/marketcap/",
        "revenue": "https://www.adyen.com/press-and-media/adyen-publishes-h2-2023-financial-results",
    },
    ("Adyen", 2024): {
        "valuation": "https://companiesmarketcap.com/adyen/marketcap/",
        "revenue": "https://investors.adyen.com/financials/2024",
    },
    ("Adyen", 2025): {
        "valuation": "https://companiesmarketcap.com/adyen/marketcap/",
        "revenue": "https://www.adyen.com/press-and-media/adyen-publishes-h2-2024-financial-results",
    },
}
