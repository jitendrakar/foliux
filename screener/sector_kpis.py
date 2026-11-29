"""
Sector-Wise Key Performance Indicators (KPI) Matrix for Management Credibility.
Factorizes core operating benchmarks across 31 Indian Industry Sectors.
"""

SECTOR_KPIS = [
    {
        'sector': 'Telecom',
        'kpi': 'ARPU',
        'indicates': 'Average revenue per customer',
        'category': 'Telecommunication',
        'icon': 'fas fa-broadcast-tower',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle',
        'symbols': ['BHARTIARTL', 'IDEA', 'TATACOMM', 'MTNL', 'INDUSTOWER'],
        'keywords': ['telecom', 'telecommunication', 'cellular', 'broadband', 'wireless']
    },
    {
        'sector': 'Banking',
        'kpi': 'Gross NPA / Net NPA',
        'indicates': 'Quality of loan book',
        'category': 'Banking & Financials',
        'icon': 'fas fa-university',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['HDFCBANK', 'ICICIBANK', 'SBIN', 'KOTAKBANK', 'AXISBANK', 'PNB', 'BANKBARODA', 'CANBK', 'UNIONBANK', 'IDFCFIRSTB', 'FEDERALBNK', 'BANDHANBNK', 'INDUSINDBK', 'YESBANK', 'AUBANK'],
        'keywords': ['bank', 'banking', 'commercial bank', 'public sector bank', 'private bank']
    },
    {
        'sector': 'NBFC',
        'kpi': 'AUM Growth & GNPA',
        'indicates': 'Lending growth and loan quality',
        'category': 'Banking & Financials',
        'icon': 'fas fa-hand-holding-usd',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['BAJFINANCE', 'BAJAJFINSV', 'SHRIRAMFIN', 'CHOLAFIN', 'MUTHOOTFIN', 'MANAPPURAM', 'POONAWALLA', 'L&TFH', 'LICHSGFIN', 'CANFINHOME', 'PNBHOUSING', 'M&MFIN'],
        'keywords': ['nbfc', 'housing finance', 'microfinance', 'lending', 'non banking']
    },
    {
        'sector': 'Insurance',
        'kpi': 'Combined Ratio',
        'indicates': 'Underwriting profitability (general insurance)',
        'category': 'Banking & Financials',
        'icon': 'fas fa-shield-alt',
        'color': 'info',
        'badge_class': 'bg-info-subtle text-info border-info-subtle',
        'symbols': ['ICICIGI', 'GICRE', 'NIACL', 'STARHEALTH'],
        'keywords': ['general insurance', 'non-life insurance', 'reinsurance', 'health insurance']
    },
    {
        'sector': 'Life Insurance',
        'kpi': 'VNB Margin',
        'indicates': 'Profitability of new policies',
        'category': 'Banking & Financials',
        'icon': 'fas fa-heartbeat',
        'color': 'danger',
        'badge_class': 'bg-danger-subtle text-danger border-danger-subtle',
        'symbols': ['LICI', 'SBILIFE', 'HDFCLIFE', 'ICICIPRULI', 'MAXFIN'],
        'keywords': ['life insurance', 'vnb', 'embedded value', 'first year premium']
    },
    {
        'sector': 'IT Services',
        'kpi': 'Revenue Growth & EBIT Margin',
        'indicates': 'Business growth and operating efficiency',
        'category': 'Technology',
        'icon': 'fas fa-laptop-code',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle',
        'symbols': ['TCS', 'INFY', 'WIPRO', 'HCLTECH', 'TECHM', 'LTIM', 'PERSISTENT', 'COFORGE', 'MPHASIS', 'KPITTECH', 'TATAELXSI', 'CYIENT'],
        'keywords': ['it services', 'software', 'information technology', 'consulting', 'cloud']
    },
    {
        'sector': 'FMCG',
        'kpi': 'Volume Growth',
        'indicates': 'Actual demand for products',
        'category': 'Consumer & Retail',
        'icon': 'fas fa-shopping-basket',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['HINDUNILVR', 'ITC', 'NESTLEIND', 'BRITANNIA', 'DABUR', 'MARICO', 'GODREJCP', 'COLPAL', 'EMAMILTD', 'TATACONSUM', 'VBL'],
        'keywords': ['fmcg', 'consumer goods', 'packaged food', 'beverages', 'personal care', 'household']
    },
    {
        'sector': 'Automobiles',
        'kpi': 'Market Share & Sales Volume',
        'indicates': 'Competitive position and demand',
        'category': 'Automotive',
        'icon': 'fas fa-car',
        'color': 'danger',
        'badge_class': 'bg-danger-subtle text-danger border-danger-subtle',
        'symbols': ['MARUTI', 'TATAMOTORS', 'M&M', 'BAJAJ-AUTO', 'EICHERMOT', 'HEROMOTOCO', 'TVSMOTOR', 'ASHOKLEY'],
        'keywords': ['automobile', 'auto', 'commercial vehicles', 'passenger vehicles', 'two wheelers', 'tractor']
    },
    {
        'sector': 'Pharmaceuticals',
        'kpi': 'R&D Productivity & EBITDA Margin',
        'indicates': 'Innovation and profitability',
        'category': 'Healthcare & Pharma',
        'icon': 'fas fa-pills',
        'color': 'info',
        'badge_class': 'bg-info-subtle text-info border-info-subtle',
        'symbols': ['SUNPHARMA', 'CIPLA', 'DRREDDY', 'DIVISLAB', 'LUPIN', 'TORNTPHARM', 'ZYDUSLIFE', 'AUROPHARMA', 'ALKEM', 'BIOCON', 'MANKIND', 'IPCALAB'],
        'keywords': ['pharma', 'pharmaceuticals', 'api', 'generic drugs', 'formulations', 'biotech']
    },
    {
        'sector': 'Hospitals',
        'kpi': 'Occupancy Rate & ARPOB',
        'indicates': 'Bed utilisation and revenue per occupied bed',
        'category': 'Healthcare & Pharma',
        'icon': 'fas fa-hospital',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['APOLLOHOSP', 'MAXHEALTH', 'FORTIS', 'MEDANTA', 'NH', 'RAINBOW', 'KIMS', 'ASTERDM'],
        'keywords': ['hospital', 'healthcare services', 'clinic', 'diagnostic', 'medical']
    },
    {
        'sector': 'Real Estate',
        'kpi': 'Pre-sales & Collections',
        'indicates': 'Sales demand and cash generation',
        'category': 'Realty',
        'icon': 'fas fa-city',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['DLF', 'GODREJPROP', 'OBEROIRLTY', 'LODHA', 'MACROTECH', 'PRESTIGE', 'SOBHA', 'BRIGADE', 'PHOENIXLTD'],
        'keywords': ['real estate', 'realty', 'property', 'residential', 'commercial real estate', 'developers']
    },
    {
        'sector': 'Cement',
        'kpi': 'Capacity Utilisation & Realisation/Tonne',
        'indicates': 'Plant efficiency and pricing',
        'category': 'Industrials & Infrastructure',
        'icon': 'fas fa-cube',
        'color': 'secondary',
        'badge_class': 'bg-secondary-subtle text-secondary border-secondary-subtle',
        'symbols': ['ULTRACEMCO', 'AMBUJACEM', 'SHREECEM', 'ACC', 'DALBHARAT', 'RAMCOCEM', 'JKCEMENT', 'HEIDELBERG'],
        'keywords': ['cement', 'building materials', 'clinker', 'ready mix concrete']
    },
    {
        'sector': 'Steel',
        'kpi': 'EBITDA/Tonne',
        'indicates': 'Profitability per tonne of steel',
        'category': 'Metals & Mining',
        'icon': 'fas fa-industry',
        'color': 'dark',
        'badge_class': 'bg-dark-subtle text-dark border-dark-subtle',
        'symbols': ['TATASTEEL', 'JSWSTEEL', 'JINDALSTEL', 'SAIL', 'APLAPOLLO', 'JSL'],
        'keywords': ['steel', 'iron and steel', 'flat steel', 'long steel', 'sponge iron']
    },
    {
        'sector': 'Oil & Gas',
        'kpi': 'Production Volume & Realisation',
        'indicates': 'Production and selling economics',
        'category': 'Oil Gas & Consumable Fuels',
        'icon': 'fas fa-gas-pump',
        'color': 'danger',
        'badge_class': 'bg-danger-subtle text-danger border-danger-subtle',
        'symbols': ['RELIANCE', 'ONGC', 'OIL', 'BPCL', 'IOC', 'HPCL', 'GAIL', 'PETRONET', 'IGL', 'MGL', 'ATGL'],
        'keywords': ['oil', 'gas', 'refinery', 'petrochemicals', 'exploration', 'city gas', 'cng', 'png']
    },
    {
        'sector': 'Power Generation',
        'kpi': 'Plant Load Factor (PLF)',
        'indicates': 'Utilisation of generation capacity',
        'category': 'Power',
        'icon': 'fas fa-bolt',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['NTPC', 'TATAPOWER', 'ADANIPOWER', 'JSWENERGY', 'TORNTPOWER', 'NHPC', 'SJVN'],
        'keywords': ['thermal power', 'power generation', 'hydro power', 'electricity', 'utility']
    },
    {
        'sector': 'Renewable Energy',
        'kpi': 'CUF',
        'indicates': 'Actual generation relative to potential',
        'category': 'Power',
        'icon': 'fas fa-solar-panel',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['ADANIGREEN', 'SUZLON', 'INOXWIND', 'IREDA', 'WAAREE', 'PREMIERENE', 'BORORENEW'],
        'keywords': ['renewable energy', 'solar', 'wind energy', 'green energy', 'cuf']
    },
    {
        'sector': 'Airlines',
        'kpi': 'RASK vs CASK',
        'indicates': 'Revenue versus cost per available seat kilometre',
        'category': 'Services',
        'icon': 'fas fa-plane',
        'color': 'info',
        'badge_class': 'bg-info-subtle text-info border-info-subtle',
        'symbols': ['INDIGO', 'SPICEJET'],
        'keywords': ['airlines', 'aviation', 'rask', 'cask', 'passenger load factor']
    },
    {
        'sector': 'Hotels',
        'kpi': 'RevPAR',
        'indicates': 'Revenue per available room',
        'category': 'Services',
        'icon': 'fas fa-hotel',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle',
        'symbols': ['INDHOTEL', 'LEMONTREE', 'EIHOTEL', 'CHALET', 'MAHLIFE'],
        'keywords': ['hotels', 'hospitality', 'resorts', 'revpar', 'arr', 'occupancy']
    },
    {
        'sector': 'Retail',
        'kpi': 'Same-Store Sales Growth (SSSG)',
        'indicates': 'Growth of existing stores',
        'category': 'Consumer & Retail',
        'icon': 'fas fa-store',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['TRENT', 'DMART', 'ABFRL', 'SHOPERSTOP', 'VMART'],
        'keywords': ['retail', 'department store', 'hypermarket', 'apparel retail', 'sssg']
    },
    {
        'sector': 'E-commerce',
        'kpi': 'Contribution Margin & GMV',
        'indicates': 'Transaction scale and unit economics',
        'category': 'Technology',
        'icon': 'fas fa-shopping-cart',
        'color': 'danger',
        'badge_class': 'bg-danger-subtle text-danger border-danger-subtle',
        'symbols': ['ZOMATO', 'SWIGGY', 'NYKAA', 'PAYTM', 'POLICYBZR', 'DELHIVERY'],
        'keywords': ['e-commerce', 'ecommerce', 'marketplace', 'food delivery', 'fintech', 'quick commerce']
    },
    {
        'sector': 'Paints',
        'kpi': 'Volume Growth & Market Share',
        'indicates': 'Demand and competitive strength',
        'category': 'Consumer & Retail',
        'icon': 'fas fa-paint-roller',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['ASIANPAINT', 'BERGEPAINT', 'KANSAINER', 'AKZOINDIA', 'INDIGOPNTS'],
        'keywords': ['paints', 'coatings', 'varnish', 'decorative paints', 'industrial paints']
    },
    {
        'sector': 'Chemicals',
        'kpi': 'Capacity Utilisation & EBITDA Margin',
        'indicates': 'Production efficiency and profitability',
        'category': 'Chemicals',
        'icon': 'fas fa-flask',
        'color': 'info',
        'badge_class': 'bg-info-subtle text-info border-info-subtle',
        'symbols': ['PIDILITIND', 'TATACHEM', 'SRF', 'DEEPAKNTR', 'NAVINFLUOR', 'AARTIIND', 'GUJALKALI', 'ATUL', 'CLEAN'],
        'keywords': ['chemicals', 'speciality chemicals', 'industrial chemicals', 'petrochemicals']
    },
    {
        'sector': 'Mining',
        'kpi': 'Production Cost per Tonne',
        'indicates': 'Cost competitiveness',
        'category': 'Metals & Mining',
        'icon': 'fas fa-mountain',
        'color': 'secondary',
        'badge_class': 'bg-secondary-subtle text-secondary border-secondary-subtle',
        'symbols': ['COALINDIA', 'NMDC', 'VEDL', 'HINDCOPPER', 'HINDZINC', 'MOIL', 'NATIONALUM'],
        'keywords': ['mining', 'mineral exploration', 'coal mining', 'iron ore', 'copper', 'zinc']
    },
    {
        'sector': 'Logistics',
        'kpi': 'Cost per Shipment & Asset Utilisation',
        'indicates': 'Delivery efficiency',
        'category': 'Services',
        'icon': 'fas fa-truck-moving',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle',
        'symbols': ['CONCOR', 'DELHIVERY', 'BLUEDART', 'MAHLOG', 'TCIEXP', 'VRLLOG', 'ALLCARGO'],
        'keywords': ['logistics', 'supply chain', 'courier', 'freight', 'transportation', 'warehousing']
    },
    {
        'sector': 'Capital Markets',
        'kpi': 'AUM & Market Share',
        'indicates': 'Assets managed and competitive position',
        'category': 'Banking & Financials',
        'icon': 'fas fa-chart-line',
        'color': 'success',
        'badge_class': 'bg-success-subtle text-success border-success-subtle',
        'symbols': ['BSE', 'MCX', 'CDSL', 'CAMS', 'IEX', 'ANGELONE', 'MOTILALOFS', 'ICICISECU'],
        'keywords': ['capital markets', 'stock exchange', 'depository', 'brokerage', 'rta']
    },
    {
        'sector': 'Asset Management',
        'kpi': 'AUM Growth & Fee Yield',
        'indicates': 'Scale and revenue generation',
        'category': 'Banking & Financials',
        'icon': 'fas fa-coins',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['HDFCAMC', 'NAM-INDIA', 'UTIAMC', 'ABSLAMC'],
        'keywords': ['asset management', 'mutual fund', 'amc', 'fund management', 'wealth management']
    },
    {
        'sector': 'Consumer Durables',
        'kpi': 'Volume Growth & Operating Margin',
        'indicates': 'Demand and profitability',
        'category': 'Consumer & Retail',
        'icon': 'fas fa-tv',
        'color': 'info',
        'badge_class': 'bg-info-subtle text-info border-info-subtle',
        'symbols': ['HAVELLS', 'VOLTAS', 'WHIRLPOOL', 'CROMPTON', 'BLUESTARCO', 'DIXON', 'AMBER', 'SYRMA', 'POLYCAB'],
        'keywords': ['consumer durables', 'home appliances', 'electronics manufacturing', 'cables', 'fans', 'air conditioners']
    },
    {
        'sector': 'Construction / EPC',
        'kpi': 'Order Book & Order Execution',
        'indicates': 'Future business visibility and execution',
        'category': 'Industrials & Infrastructure',
        'icon': 'fas fa-hard-hat',
        'color': 'dark',
        'badge_class': 'bg-dark-subtle text-dark border-dark-subtle',
        'symbols': ['LT', 'KNRCON', 'PNCINFRA', 'NCC', 'NBCC', 'IRCON', 'KPTL', 'ENGINERSIN'],
        'keywords': ['construction', 'epc', 'infrastructure', 'contracting', 'civil engineering']
    },
    {
        'sector': 'Jewellery',
        'kpi': 'Same-Store Sales Growth & Inventory Turnover',
        'indicates': 'Sales productivity and inventory efficiency',
        'category': 'Consumer & Retail',
        'icon': 'fas fa-gem',
        'color': 'warning',
        'badge_class': 'bg-warning-subtle text-warning border-warning-subtle',
        'symbols': ['TITAN', 'KALYANKJIL', 'SENCO', 'THANGAMAYL', 'TBZ'],
        'keywords': ['jewellery', 'jewelry', 'gold jewellery', 'diamond jewellery', 'ornaments']
    },
    {
        'sector': 'Education',
        'kpi': 'Student Enrolment & Revenue per Student',
        'indicates': 'Business growth and monetisation',
        'category': 'Services',
        'icon': 'fas fa-graduation-cap',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle',
        'symbols': ['CAREERP', 'NIITLTD', 'APTECHT', 'ZEELEARN'],
        'keywords': ['education', 'edtech', 'training', 'schools', 'coaching', 'learning']
    },
    {
        'sector': 'Defence',
        'kpi': 'Order Book & Order Execution',
        'indicates': 'Future revenue visibility and delivery',
        'category': 'Industrials & Infrastructure',
        'icon': 'fas fa-shield-virus',
        'color': 'danger',
        'badge_class': 'bg-danger-subtle text-danger border-danger-subtle',
        'symbols': ['HAL', 'BEL', 'BHEL', 'MAZDOCK', 'COCHINSHIP', 'GRSE', 'BDL', 'DATAPATTNS', 'PARAS', 'ZEN'],
        'keywords': ['defence', 'defense', 'aerospace', 'shipbuilding', 'missiles', 'military', 'radars']
    }
]

# Map for O(1) lookup by sector name
SECTOR_MAP = {item['sector'].lower(): item for item in SECTOR_KPIS}

def get_company_sector_kpi(company):
    """
    Resolves the exact Sector / Industry KPI benchmark for a given Company instance.
    Checks explicit symbols, industry matches, sector matches, and name heuristics.
    """
    sym = (getattr(company, 'nse_symbol', '') or '').upper().strip()
    name = (getattr(company, 'name', '') or '').lower()
    ind = (getattr(company, 'industry', '') or '').lower()
    sec = (getattr(company, 'sector', '') or '').lower()

    # 1. Exact symbol match (Highest Precision)
    for kpi in SECTOR_KPIS:
        if sym in kpi['symbols']:
            return kpi

    # 2. Industry / Sector / Name keyword match
    text_haystack = f"{name} {ind} {sec}"
    for kpi in SECTOR_KPIS:
        for kw in kpi['keywords']:
            if kw in text_haystack:
                return kpi

    # 3. Fallback based on broader sector categories
    if 'bank' in text_haystack or 'financial' in text_haystack:
        return SECTOR_MAP.get('banking')
    if 'it' in text_haystack or 'tech' in text_haystack:
        return SECTOR_MAP.get('it services')
    if 'auto' in text_haystack:
        return SECTOR_MAP.get('automobiles')
    if 'pharma' in text_haystack or 'health' in text_haystack:
        return SECTOR_MAP.get('pharmaceuticals')
    if 'power' in text_haystack:
        return SECTOR_MAP.get('power generation')
    if 'metal' in text_haystack or 'mining' in text_haystack:
        return SECTOR_MAP.get('steel')
    if 'consumer' in text_haystack or 'retail' in text_haystack:
        return SECTOR_MAP.get('fmcg')

    # Default fallback
    return {
        'sector': company.industry or company.sector or 'Diversified',
        'kpi': 'Revenue Growth & Operating Margin',
        'indicates': 'Core business scale and profitability',
        'category': 'General',
        'icon': 'fas fa-chart-line',
        'color': 'primary',
        'badge_class': 'bg-primary-subtle text-primary border-primary-subtle'
    }
