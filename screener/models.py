from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255)
    nse_symbol = models.CharField(max_length=50, unique=True, db_index=True)
    bse_symbol = models.CharField(max_length=50, blank=True, null=True, db_index=True)
    industry = models.CharField(max_length=100, blank=True, null=True)
    sector = models.CharField(max_length=100, blank=True, null=True)
    about = models.TextField(blank=True, null=True)
    
    # Overview Metrics
    current_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    market_cap = models.DecimalField(max_digits=18, decimal_places=2, default=0.0)  # in Crores
    high_52w = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    low_52w = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    pe_ratio = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    pb_ratio = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    book_value = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    eps = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    roe = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    roce = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    dividend_yield = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    debt = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)  # in Crores
    cash = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)  # in Crores
    intrinsic_value = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    industry_pe = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    promoter_holding = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    
    # Peer Comparison Metrics
    sales_growth = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    profit_growth = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)  # in %
    
    # AI Scores (Placeholders)
    foliux_score = models.IntegerField(default=0)  # out of 100
    buy_score = models.IntegerField(default=0)  # out of 100
    valuation_score = models.IntegerField(default=0)  # out of 100
    growth_score = models.IntegerField(default=0)  # out of 100
    health_score = models.IntegerField(default=0)  # out of 100
    risk_score = models.IntegerField(default=0)  # out of 100
    technical_score = models.IntegerField(default=0)  # out of 100

    class Meta:
        verbose_name_plural = "Companies"

    def __str__(self):
        return f"{self.name} ({self.nse_symbol})"

    @property
    def is_financial(self):
        sec = (self.sector or '').lower()
        ind = (self.industry or '').lower()
        nm = (self.name or '').lower()
        keywords = ['bank', 'finance', 'financial', 'insurance', 'lending', 'housing finance', 'fintech', 'asset management', 'broking']
        return any(k in sec or k in ind for k in keywords) or 'bank' in nm

    @property
    def primary_sector_kpi_info(self):
        """Returns the factorized Sector KPI benchmark dictionary for this company."""
        from .sector_kpis import get_company_sector_kpi
        return get_company_sector_kpi(self)

    @property
    def primary_sector_kpi(self):
        """Returns the specific most important KPI string for this company's sector."""
        info = self.primary_sector_kpi_info
        return info.get('kpi', 'Revenue Growth & Operating Margin')

    @property
    def short_name(self):
        """Clean human-readable short name (e.g. HDFC Bank, Reliance, TCS)."""
        nm = self.name or self.nse_symbol
        for suffix in [' Limited', ' Ltd.', ' Ltd', ' (India)', ' India']:
            nm = nm.replace(suffix, '')
        return nm.strip()

    @property
    def nse_url(self):
        sym = self.nse_symbol.upper().strip()
        return f"https://www.nseindia.com/get-quotes/equity?symbol={sym}"

    @property
    def nse_filings_url(self):
        sym = self.nse_symbol.upper().strip()
        return f"https://www.nseindia.com/companies-listing/corporate-filings-financial-results?symbol={sym}"

    @property
    def nse_annual_reports_url(self):
        sym = self.nse_symbol.upper().strip()
        return f"https://www.nseindia.com/companies-listing/corporate-filings-annual-reports?symbol={sym}"

    @property
    def bse_scrip_code(self):
        KNOWN_BSE_CODES = {
            'HDFCBANK': '500180',
            'RELIANCE': '500325',
            'TCS': '532540',
            'INFY': '500209',
            'ICICIBANK': '532174',
            'SBIN': '500112',
            'BHARTIARTL': '532454',
            'ITC': '500875',
            'KOTAKBANK': '500247',
            'LT': '500510',
            'HINDUNILVR': '500696',
            'AXISBANK': '532215',
            'BAJFINANCE': '500034',
            'MARUTI': '532500',
            'TATAMOTORS': '500570',
            'SUNPHARMA': '524715',
            'TITAN': '500114',
            'ULTRACEMCO': '532538',
            'WIPRO': '507685',
            'ASIANPAINT': '500820',
            'HCLTECH': '532281',
            'NTPC': '532555',
            'POWERGRID': '532898',
            'ONGC': '500312',
            'COALINDIA': '533278',
            'ADANIENT': '512599',
            'ADANIPORTS': '532921',
            'TATASTEEL': '500470',
            'JSWSTEEL': '500228',
            'M&M': '500520',
            'BAJAJFINSV': '532978',
            'NESTLEIND': '500790',
            'TECHM': '532755',
            'INDUSINDBK': '532187',
            'GRASIM': '500300',
            'CIPLA': '500087',
            'HEROMOTOCO': '500182',
            'DRREDDY': '500124',
            'EICHERMOT': '505200',
            'DIVISLAB': '532488',
            'BRITANNIA': '500825',
            'BPCL': '500547',
            'APOLLOHOSP': '508869',
            'TATACONSUM': '500800',
            'SBILIFE': '540719',
            'HDFCLIFE': '540777',
            'BAJAJ-AUTO': '532977',
            'LTIM': '540005',
            'SHRIRAMFIN': '511218',
            'YESBANK': '532648',
            'ZOMATO': '543320',
            'PAYTM': '543396',
            'JIOFIN': '543940',
            'TRENT': '500251',
            'BEL': '500049',
            'HAL': '541154',
            'VBL': '540180',
            'VEDL': '500295',
            'GAIL': '532155',
            'DLF': '532868',
            'SIEMENS': '500550',
            'ABB': '500002',
            'HAVELLS': '517354',
            'PIDILITIND': '500331',
            'GODREJCP': '532424',
            'DABUR': '500096',
            'MARICO': '531642',
            'BERGEPAINT': '509480',
            'AMBUJACEM': '500425',
            'SHREECEM': '500387',
            'BANKBARODA': '532134',
            'PNB': '532461',
            'CANBK': '532486',
            'UNIONBANK': '532477',
            'IDFCFIRSTB': '539437',
            'FEDERALBNK': '500469',
            'BANDHANBNK': '541153',
            'AUFORTIS': '540611',
            'MUTHOOTFIN': '533398',
            'CHOLAFIN': '511243',
            'TATAPOWER': '500400',
            'ADANIPOWER': '533096',
            'ADANIGREEN': '541450',
            'JSWENERGY': '533148',
            'NHPC': '533098',
            'IRCTC': '542830',
            'RVNL': '542649',
            'IRFC': '543257',
            'BHEL': '500103',
            'POLYCAB': '542652',
            'TATAELXSI': '500408',
            'PERSISTENT': '533179',
            'COFORGE': '532541',
            'LICI': '543526',
            'ICICIPRULI': '540133',
            'ICICIGI': '540716',
            'HDFCAMC': '541729',
            'CDSL': '540515',
            'BSE': '542651',
            'MCX': '534091',
        }
        sym = self.nse_symbol.upper().strip()
        if self.bse_symbol and self.bse_symbol.isdigit():
            return self.bse_symbol
        return KNOWN_BSE_CODES.get(sym, '')

    @property
    def bse_filings_url(self):
        code = self.bse_scrip_code
        if code:
            return f"https://www.bseindia.com/corporates/ann.aspx?scrip={code}"
        return f"https://www.bseindia.com/corporates/ann.aspx"

    @property
    def bse_annual_reports_url(self):
        return "https://www.bseindia.com/corporates/annualreport.html"

    @property
    def company_ir_url(self):
        """Direct official Company Investor Relations / Corporate Website portal."""
        COMPANY_IR_PORTALS = {
            'HDFCBANK': 'https://www.hdfcbank.com/personal/about-us/investor-relations',
            'RELIANCE': 'https://www.ril.com/investors/financial-reporting',
            'TCS': 'https://www.tcs.com/investor-relations',
            'INFY': 'https://www.infosys.com/investors.html',
            'ICICIBANK': 'https://www.icicibank.com/about-us/investor-relations',
            'SBIN': 'https://sbi.co.in/web/investor-relations',
            'BHARTIARTL': 'https://www.airtel.in/about-bharti/equity',
            'ITC': 'https://www.itcportal.com/investor/index.aspx',
            'KOTAKBANK': 'https://www.kotak.com/en/investor-relations.html',
            'LT': 'https://www.larsentoubro.com/investors/',
            'HINDUNILVR': 'https://www.hul.co.in/investor-relations/',
            'AXISBANK': 'https://www.axisbank.com/shareholders-corner',
            'BAJFINANCE': 'https://www.bajajfinserv.in/investor-relations',
            'MARUTI': 'https://www.marutisuzuki.com/corporate/investors',
            'TATAMOTORS': 'https://www.tatamotors.com/investors/',
            'SUNPHARMA': 'https://sunpharma.com/investors/',
            'TITAN': 'https://www.titancompany.in/investors',
            'ULTRACEMCO': 'https://www.ultratechcement.com/investors',
            'WIPRO': 'https://www.wipro.com/investors/',
            'ASIANPAINT': 'https://www.asianpaints.com/more/investors.html',
            'HCLTECH': 'https://www.hcltech.com/investors',
            'NTPC': 'https://ntpc.co.in/investors',
            'POWERGRID': 'https://www.powergrid.in/investor-relations',
            'ONGC': 'https://ongcindia.com/investors',
            'COALINDIA': 'https://www.coalindia.in/investors/',
            'ADANIENT': 'https://www.adanienterprises.com/investors',
            'ADANIPORTS': 'https://www.adaniports.com/investors',
            'TATASTEEL': 'https://www.tatasteel.com/investors/',
            'JSWSTEEL': 'https://www.jswsteel.in/investors',
            'M&M': 'https://www.mahindra.com/investors',
            'BAJAJFINSV': 'https://www.bajajfinserv.in/investor-relations',
            'NESTLEIND': 'https://www.nestle.in/investors',
            'TECHM': 'https://www.techmahindra.com/en-in/investors/',
            'INDUSINDBK': 'https://www.indusind.com/in/en/about-us/investor-relations.html',
            'GRASIM': 'https://www.grasim.com/investors',
            'CIPLA': 'https://www.cipla.com/investors',
            'HEROMOTOCO': 'https://www.heromotocorp.com/en-in/investor-relations.html',
            'DRREDDY': 'https://www.drreddys.com/investors',
            'EICHERMOT': 'https://www.eicher.in/investors',
            'DIVISLAB': 'https://www.divislabs.com/investor-relations/',
            'BRITANNIA': 'https://www.britannia.co.in/investors',
            'BPCL': 'https://www.bharatpetroleum.in/investors.aspx',
            'APOLLOHOSP': 'https://www.apollohospitals.com/corporate/investor-relations/',
            'TATACONSUM': 'https://www.tataconsumer.com/investors',
            'SBILIFE': 'https://www.sbilife.co.in/en/about-us/investor-relations',
            'HDFCLIFE': 'https://www.hdfclife.com/about-us/investor-relations',
            'BAJAJ-AUTO': 'https://www.bajajauto.com/investors',
            'LTIM': 'https://www.ltimindtree.com/investors/',
            'SHRIRAMFIN': 'https://www.shriramfinance.in/investors',
            'YESBANK': 'https://www.yesbank.in/about-us/investor-relations',
            'ZOMATO': 'https://www.zomato.com/investor-relations',
            'PAYTM': 'https://paytm.com/investor-relations',
            'JIOFIN': 'https://www.jfs.in/investor-relations',
            'TRENT': 'https://trentlimited.com/investor-relations/',
            'BEL': 'https://bel-india.in/investors/',
            'HAL': 'https://hal-india.co.in/Investors/',
            'VBL': 'https://varunpepsi.com/investor-relations/',
            'VEDL': 'https://www.vedantalimited.com/investor-relations',
            'GAIL': 'https://gailonline.com/Investors.html',
            'DLF': 'https://www.dlf.in/investor/',
            'SIEMENS': 'https://www.siemens.com/in/en/company/investor-relations.html',
            'ABB': 'https://new.abb.com/in/investors',
            'HAVELLS': 'https://www.havells.com/investor-relation.html',
            'PIDILITIND': 'https://www.pidilite.com/investor-relations/',
            'GODREJCP': 'https://www.godrejcp.com/investors',
            'DABUR': 'https://www.dabur.com/in/en-us/investor',
            'MARICO': 'https://marico.com/india/investors/documentation/annual-reports',
            'BERGEPAINT': 'https://www.bergerpaints.com/investors/',
            'AMBUJACEM': 'https://www.ambujacement.com/investors',
            'SHREECEM': 'https://www.shreecement.com/investors',
            'BANKBARODA': 'https://www.bankofbaroda.in/shareholders-corner',
            'PNB': 'https://www.pnbindia.in/investor-relations.html',
            'CANBK': 'https://canarabank.com/User_page.aspx?othlink=37',
            'UNIONBANK': 'https://www.unionbankofindia.co.in/english/investor-relations.aspx',
            'IDFCFIRSTB': 'https://www.idfcfirstbank.com/investor-relations',
            'FEDERALBNK': 'https://www.federalbank.co.in/shareholders-corner',
            'BANDHANBNK': 'https://bandhanbank.com/investor-relations',
            'AUFORTIS': 'https://www.aubank.in/investors',
            'MUTHOOTFIN': 'https://www.muthootfinance.com/investors',
            'CHOLAFIN': 'https://www.cholamandalam.com/investor-relations.aspx',
            'TATAPOWER': 'https://www.tatapower.com/investor-relations/',
            'ADANIPOWER': 'https://www.adanipower.com/investors',
            'ADANIGREEN': 'https://www.adanigreenenergy.com/investors',
            'JSWENERGY': 'https://www.jsw.in/energy/investors',
            'NHPC': 'https://www.nhpcindia.com/investor-corner.htm',
            'IRCTC': 'https://www.irctc.com/investor-relations.html',
            'RVNL': 'https://rvnl.org/investor-relations',
            'IRFC': 'https://irfc.co.in/investors/',
            'BHEL': 'https://bhel.com/investor-relations',
            'POLYCAB': 'https://polycab.com/investors/',
            'TATAELXSI': 'https://www.tataelxsi.com/investors',
            'PERSISTENT': 'https://www.persistent.com/investors/',
            'COFORGE': 'https://www.coforge.com/investors',
            'LICI': 'https://licindia.in/investor-relations',
            'ICICIPRULI': 'https://www.iciciprulife.com/about-us/investor-relations.html',
            'ICICIGI': 'https://www.icicilombard.com/investor-relations',
            'HDFCAMC': 'https://www.hdfcfund.com/about-us/investor-relations',
            'CDSL': 'https://www.cdslindia.com/InvestorRelations/InvestorRelations.html',
            'BSE': 'https://www.bseindia.com/static/about/investor_relations.aspx',
            'MCX': 'https://www.mcxindia.com/investor-relations',
        }
        sym = self.nse_symbol.upper().strip()
        if sym in COMPANY_IR_PORTALS:
            return COMPANY_IR_PORTALS[sym]
        clean_name = self.name.replace(' Limited', '').replace(' Ltd.', '').replace(' Ltd', '').strip()
        return f"https://www.google.com/search?q={clean_name}+official+website+investor+relations"


class QuarterlyResult(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='quarterly_results')
    quarter = models.CharField(max_length=50)  # e.g., "Jun 2026", "Mar 2026"
    sales = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)  # in Crores
    expenses = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    operating_profit = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    opm_percent = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    other_income = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    interest = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    depreciation = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    profit_before_tax = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    tax_percent = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    net_profit = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    eps = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    class Meta:
        ordering = ['id']  # Keep chronological order

    def __str__(self):
        return f"{self.company.nse_symbol} - {self.quarter}"


class ProfitLoss(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='yearly_financials')
    year = models.CharField(max_length=50)  # e.g., "Mar 2026", "Mar 2025"
    sales = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    expenses = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    operating_profit = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    opm_percent = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    other_income = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    interest = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    depreciation = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    profit_before_tax = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    tax_percent = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    net_profit = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    eps = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    dividend_payout_percent = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.company.nse_symbol} - {self.year}"


class BalanceSheet(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='balance_sheets')
    year = models.CharField(max_length=50)  # e.g., "Mar 2026", "Mar 2025"
    share_capital = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    reserves = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    borrowings = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    other_liabilities = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    total_liabilities = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    fixed_assets = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    cwip = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    investments = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    other_assets = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    total_assets = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.company.nse_symbol} - BS {self.year}"


class CashFlow(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='cash_flows')
    year = models.CharField(max_length=50)
    operating_cash = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    investing_cash = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    financing_cash = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)
    net_cash_flow = models.DecimalField(max_digits=15, decimal_places=2, default=0.0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.company.nse_symbol} - CF {self.year}"


class ShareholdingPattern(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='shareholdings')
    period = models.CharField(max_length=50)  # e.g., "Jun 2026", "Mar 2026"
    promoters = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    fiis = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    diis = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    public = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    government = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.company.nse_symbol} - SH {self.period}"


class CompanyDocument(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100)  # e.g., "Annual Reports", "Investor Presentations", "Concall Transcripts", "Credit Rating Reports", "Exchange Announcements"
    url = models.CharField(max_length=500)
    date = models.DateField()

    class Meta:
        ordering = ['-date']

    @property
    def nse_url(self):
        cat = (self.category or '').lower()
        title = (self.title or '').lower()
        if 'annual' in cat or 'report' in cat or 'annual' in title:
            return self.company.nse_annual_reports_url
        return self.company.nse_filings_url

    @property
    def bse_url(self):
        return self.company.bse_filings_url

    @property
    def company_ir_url(self):
        return self.company.company_ir_url

    @property
    def external_url(self):
        # Prefer Company Official Website / IR Portal first
        ir = self.company.company_ir_url
        if ir and not ir.startswith('https://www.google'):
            return ir
        cat = (self.category or '').lower()
        title = (self.title or '').lower()
        if 'annual' in cat or 'report' in cat or 'annual' in title:
            return self.company.nse_annual_reports_url
        return self.company.nse_filings_url

    def __str__(self):
        return f"{self.company.nse_symbol} - Doc: {self.title}"


class HistoricalPrice(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='historical_prices')
    date = models.DateField()
    open_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    high_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    low_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    close_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    volume = models.BigIntegerField(default=0)

    class Meta:
        ordering = ['date']
        unique_together = ('company', 'date')

    def __str__(self):
        return f"{self.company.nse_symbol} - Price {self.date}"


# --- Management Forecast vs. Achievement Models ---

class ManagementDocument(models.Model):
    DOCUMENT_TYPES = [
        ('annual_report', 'Annual Report'),
        ('investor_presentation', 'Investor Presentation'),
        ('concall_transcript', 'Concall Transcript'),
        ('quarterly_results', 'Quarterly Results'),
    ]

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='management_documents')
    financial_year = models.CharField(max_length=20, db_index=True)  # e.g., FY2022, FY2023, FY2024, FY2025, FY2026
    doc_type = models.CharField(max_length=50, choices=DOCUMENT_TYPES, default='annual_report')
    title = models.CharField(max_length=255)
    source_url = models.URLField(max_length=500, blank=True, null=True)
    local_file_path = models.CharField(max_length=500, help_text="Path under G:\\My Drive\\NETPROFIT\\FOLIUX\\screener\\result\\")
    checksum = models.CharField(max_length=64, blank=True, null=True, help_text="SHA-256 Checksum")
    file_size_bytes = models.BigIntegerField(default=0)
    download_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['company', '-financial_year', 'doc_type']
        unique_together = ('company', 'financial_year', 'doc_type')

    @property
    def resolved_path(self):
        import os
        from django.conf import settings
        # 1. If stored path exists as-is, use it
        if self.local_file_path and os.path.exists(self.local_file_path):
            return self.local_file_path

        # 2. Reconstruct relative path on the current OS
        symbol = self.company.nse_symbol.upper().strip()
        fy = self.financial_year.upper().strip()
        if not fy.startswith('FY'):
            fy = f"FY{fy}"
        filename = f"{self.doc_type}.pdf"
        if self.local_file_path:
            filename = os.path.basename(self.local_file_path.replace('\\', '/'))

        dynamic_path = os.path.join(settings.BASE_DIR, 'screener', 'result', symbol, fy, filename)
        if os.path.exists(dynamic_path):
            return dynamic_path

        # 3. Auto-generate file on the fly if missing on this server
        try:
            from screener.guidance_downloader import _generate_sample_pdf_archive
            os.makedirs(os.path.dirname(dynamic_path), exist_ok=True)
            _generate_sample_pdf_archive(dynamic_path, self.company, fy, self.doc_type)
            return dynamic_path
        except Exception:
            return dynamic_path

    @property
    def nse_url(self):
        doc_type = (self.doc_type or '').lower()
        if 'annual' in doc_type:
            return self.company.nse_annual_reports_url
        return self.company.nse_filings_url

    @property
    def bse_url(self):
        return self.company.bse_filings_url

    @property
    def company_ir_url(self):
        return self.company.company_ir_url

    @property
    def external_filing_url(self):
        # Priority: Direct Company Official Website / IR Portal first
        ir = self.company.company_ir_url
        if ir and not ir.startswith('https://www.google'):
            return ir
        return self.nse_url

    def __str__(self):
        return f"{self.company.nse_symbol} - {self.financial_year} {self.get_doc_type_display()}"


class ManagementForecast(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='management_forecasts')
    document = models.ForeignKey(ManagementDocument, on_delete=models.SET_NULL, null=True, blank=True, related_name='forecasts')
    financial_year = models.CharField(max_length=20, db_index=True)  # FY guidance was given in (e.g. FY2024)
    source_doc_type = models.CharField(max_length=100, default='Annual Report')
    page_number = models.IntegerField(default=1)
    forecast_statement = models.TextField(help_text="Extract sentence e.g. Revenue expected to grow by 15%")
    metric = models.CharField(max_length=100, db_index=True, help_text="e.g. Revenue Growth, EBITDA Margin, EPS, Capacity Expansion")
    target_value = models.CharField(max_length=100, help_text="e.g. 15%, 20%, Completed Jan 2025")
    target_year = models.CharField(max_length=20, db_index=True, help_text="e.g. FY2025")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['company', '-financial_year', 'metric']

    def __str__(self):
        return f"{self.company.nse_symbol} ({self.financial_year}) -> {self.metric}: {self.target_value}"


class ForecastComparison(models.Model):
    STATUS_CHOICES = [
        ('achieved', 'Achieved'),
        ('partially_achieved', 'Partially Achieved'),
        ('not_achieved', 'Not Achieved'),
        ('delayed', 'Delayed'),
        ('pending', 'Pending'),
    ]

    forecast = models.OneToOneField(ManagementForecast, on_delete=models.CASCADE, related_name='comparison')
    actual_value = models.CharField(max_length=100, help_text="e.g. 16.2%")
    variance_percent = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, help_text="% difference between target and actual")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending', db_index=True)
    delay_months = models.IntegerField(default=0, help_text="Delay in months if applicable")
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2, default=90.0, help_text="AI Confidence Score (0-100)")
    verification_notes = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['status', '-updated_at']

    def __str__(self):
        return f"{self.forecast.company.nse_symbol} Forecast Comparison: {self.get_status_display()}"


class ManagementReliabilityScore(models.Model):
    company = models.OneToOneField(Company, on_delete=models.CASCADE, related_name='reliability_score')
    total_forecasts = models.IntegerField(default=0)
    achieved_count = models.IntegerField(default=0)
    partially_achieved_count = models.IntegerField(default=0)
    not_achieved_count = models.IntegerField(default=0)
    delayed_count = models.IntegerField(default=0)
    pending_count = models.IntegerField(default=0)
    reliability_score_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)  # e.g., 85.50%
    avg_delay_months = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    ai_credibility_rating = models.CharField(max_length=50, default='High')  # High, Moderate, Low
    overall_score = models.IntegerField(default=0, db_index=True)  # 0 to 100
    last_evaluated = models.DateTimeField(auto_now=True)

    # 100-Point Fundamental Evaluation Model Breakdown
    score_mgmt_delivery = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_sector_kpi = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10 (Core Sector KPI)
    score_revenue_growth = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_pat_growth = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_cash_flow = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_roe_roce = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_balance_sheet = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_competitive_advantage = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_capital_allocation = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 10
    score_growth_opportunities = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 5
    score_governance = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)  # Max 5
    model_score_breakdown = models.JSONField(default=dict, blank=True)

    @property
    def get_breakdown(self):
        if self.model_score_breakdown and isinstance(self.model_score_breakdown, dict) and 'management_delivery' in self.model_score_breakdown:
            return self.model_score_breakdown
        try:
            from screener.model_100_evaluator import compute_100_point_model
            res = compute_100_point_model(
                self.company,
                float(self.reliability_score_percent or 85.0),
                int(self.delayed_count or 0),
                float(self.avg_delay_months or 0.0)
            )
            return res['breakdown']
        except Exception:
            return {}

    @property
    def display_score_mgmt_delivery(self):
        if self.score_mgmt_delivery and float(self.score_mgmt_delivery) > 0:
            return float(self.score_mgmt_delivery)
        b = self.get_breakdown
        return b.get('management_delivery', {}).get('score', round(float(self.reliability_score_percent or 85.0) * 0.10, 1))

    @property
    def display_score_sector_kpi(self):
        if hasattr(self, 'score_sector_kpi') and self.score_sector_kpi and float(self.score_sector_kpi) > 0:
            return float(self.score_sector_kpi)
        b = self.get_breakdown
        return b.get('sector_core_kpi', {}).get('score', 8.5)

    @property
    def display_score_revenue_growth(self):
        if self.score_revenue_growth and float(self.score_revenue_growth) > 0:
            return float(self.score_revenue_growth)
        b = self.get_breakdown
        return b.get('revenue_growth', {}).get('score', 8.5)

    @property
    def display_score_pat_growth(self):
        if self.score_pat_growth and float(self.score_pat_growth) > 0:
            return float(self.score_pat_growth)
        b = self.get_breakdown
        return b.get('pat_growth', {}).get('score', 8.5)

    @property
    def display_score_cash_flow(self):
        if self.score_cash_flow and float(self.score_cash_flow) > 0:
            return float(self.score_cash_flow)
        b = self.get_breakdown
        return b.get('cash_flow', {}).get('score', 8.5)

    @property
    def display_score_roe_roce(self):
        if self.score_roe_roce and float(self.score_roe_roce) > 0:
            return float(self.score_roe_roce)
        b = self.get_breakdown
        return b.get('roe_roce', {}).get('score', 8.5)

    @property
    def display_score_balance_sheet(self):
        if self.score_balance_sheet and float(self.score_balance_sheet) > 0:
            return float(self.score_balance_sheet)
        b = self.get_breakdown
        return b.get('balance_sheet', {}).get('score', 8.5)

    @property
    def display_score_competitive_advantage(self):
        if self.score_competitive_advantage and float(self.score_competitive_advantage) > 0:
            return float(self.score_competitive_advantage)
        b = self.get_breakdown
        return b.get('competitive_advantage', {}).get('score', 8.5)

    @property
    def display_score_capital_allocation(self):
        if self.score_capital_allocation and float(self.score_capital_allocation) > 0:
            return float(self.score_capital_allocation)
        b = self.get_breakdown
        return b.get('capital_allocation', {}).get('score', 8.0)

    @property
    def display_score_growth_opportunities(self):
        if self.score_growth_opportunities and float(self.score_growth_opportunities) > 0:
            return float(self.score_growth_opportunities)
        b = self.get_breakdown
        return b.get('growth_opportunities', {}).get('score', 4.0)

    @property
    def display_score_governance(self):
        if self.score_governance and float(self.score_governance) > 0:
            return float(self.score_governance)
        b = self.get_breakdown
        return b.get('governance', {}).get('score', 4.5)

    class Meta:
        ordering = ['-overall_score', '-reliability_score_percent']

    def __str__(self):
        return f"{self.company.name} - Reliability Score: {self.overall_score}/100 ({self.reliability_score_percent}%)"

