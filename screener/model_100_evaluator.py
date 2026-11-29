import os
from screener.models import Company, ManagementForecast, ManagementReliabilityScore

def _evaluate_sector_core_kpi(company: Company, reliability_pct: float, delayed_count: int) -> tuple:
    """
    Evaluates the company against its specific sector-wise Core KPI (Weight: 10 pts).
    Returns (score_sector_kpi, kpi_name, sector_name).
    """
    kpi_info = company.primary_sector_kpi_info
    sector = (kpi_info.get('sector') or '').lower()
    kpi_name = kpi_info.get('kpi', 'Revenue Growth & Operating Margin')
    sector_name = kpi_info.get('sector', 'General')

    sg = float(company.sales_growth) if company.sales_growth else 12.0
    pg = float(company.profit_growth) if company.profit_growth else 14.0
    roe = float(company.roe) if company.roe else 15.0
    roce = float(company.roce) if company.roce else 16.0

    # 1. Fundamental Sector Benchmark Scoring
    if 'bank' in sector:
        # Banking: Gross NPA / Net NPA (Loan Book Quality)
        if roe >= 16.0 and pg >= 14.0:
            base_score = 10.0
        elif roe >= 13.0 and pg >= 9.0:
            base_score = 8.5
        elif roe >= 9.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif 'nbfc' in sector:
        # NBFC: AUM Growth & GNPA
        if sg >= 18.0 and roe >= 14.0:
            base_score = 10.0
        elif sg >= 12.0 and roe >= 11.0:
            base_score = 8.5
        elif sg >= 6.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif 'telecom' in sector:
        # Telecom: ARPU (Average Revenue Per User)
        if sg >= 14.0 and roce >= 12.0:
            base_score = 10.0
        elif sg >= 8.0:
            base_score = 8.5
        elif sg >= 3.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif 'it' in sector or 'tech' in sector:
        # IT Services: Revenue Growth & EBIT Margin
        if sg >= 14.0 and roce >= 20.0:
            base_score = 10.0
        elif sg >= 8.0 and roce >= 15.0:
            base_score = 8.5
        elif sg >= 4.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif 'defence' in sector or 'epc' in sector or 'construction' in sector:
        # Defence / EPC: Order Book & Order Execution
        if delayed_count == 0 and sg >= 12.0:
            base_score = 10.0
        elif delayed_count <= 1 and sg >= 7.0:
            base_score = 8.5
        elif delayed_count <= 2:
            base_score = 7.0
        else:
            base_score = 5.0
    elif any(s in sector for s in ['fmcg', 'retail', 'jewellery', 'paints', 'durables']):
        # FMCG / Retail / Jewellery: Volume Growth / SSSG & Inventory Turnover
        if sg >= 12.0 and roce >= 18.0:
            base_score = 10.0
        elif sg >= 7.0 and roce >= 13.0:
            base_score = 8.5
        elif sg >= 3.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif 'auto' in sector:
        # Automobiles: Market Share & Sales Volume
        if sg >= 15.0 and roce >= 15.0:
            base_score = 10.0
        elif sg >= 9.0 and roce >= 12.0:
            base_score = 8.5
        elif sg >= 4.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif any(s in sector for s in ['pharma', 'hospital', 'health']):
        # Pharma / Hospitals: R&D Productivity & Margin / Occupancy & ARPOB
        if roce >= 17.0 and pg >= 12.0:
            base_score = 10.0
        elif roce >= 13.0 and pg >= 8.0:
            base_score = 8.5
        elif roce >= 8.0:
            base_score = 7.0
        else:
            base_score = 5.0
    elif any(s in sector for s in ['power', 'renewable', 'oil', 'gas', 'cement', 'steel', 'mining', 'chemical']):
        # Heavy Industries: Capacity Utilisation, PLF, CUF, EBITDA/Tonne
        if roce >= 15.0 and sg >= 10.0:
            base_score = 10.0
        elif roce >= 11.0:
            base_score = 8.5
        elif roce >= 7.0:
            base_score = 7.0
        else:
            base_score = 5.0
    else:
        # General Cross-Sector Benchmark
        if float(reliability_pct) >= 85.0 and sg >= 10.0:
            base_score = 9.0
        elif float(reliability_pct) >= 70.0:
            base_score = 8.0
        else:
            base_score = 6.5

    # 2. Check if company has matching guidance forecasts for its core KPI
    kpi_tokens = [w.lower() for w in kpi_name.replace('&', ' ').replace('/', ' ').split() if len(w) > 2]
    matching_forecasts = []
    if hasattr(company, 'management_forecasts'):
        all_forecasts = company.management_forecasts.all()
        for f in all_forecasts:
            m = (f.metric or '').lower()
            stmt = (f.forecast_statement or '').lower()
            if any(t in m or t in stmt for t in kpi_tokens):
                matching_forecasts.append(f)

    if matching_forecasts:
        fc_scores = []
        for mf in matching_forecasts:
            if hasattr(mf, 'comparison'):
                st = mf.comparison.status
                if st == 'achieved':
                    fc_scores.append(10.0)
                elif st == 'partially_achieved':
                    fc_scores.append(7.5)
                elif st == 'delayed':
                    fc_scores.append(6.0)
                else:
                    fc_scores.append(4.0)
        if fc_scores:
            avg_fc = sum(fc_scores) / len(fc_scores)
            final_score = round(0.5 * base_score + 0.5 * avg_fc, 1)
        else:
            final_score = base_score
    else:
        final_score = base_score

    final_score = max(2.0, min(10.0, round(final_score, 1)))
    return final_score, kpi_name, sector_name


def compute_100_point_model(company: Company, reliability_pct: float, delayed_count: int, avg_delay_months: float) -> dict:
    # 1. Management integrity and guidance delivery (Weight: 10)
    score_mgmt = round((float(reliability_pct) / 100.0) * 10.0, 1)

    # 2. Sector Core KPI delivery & benchmark performance (Weight: 10)
    score_sector_kpi, kpi_name, sector_name = _evaluate_sector_core_kpi(company, reliability_pct, delayed_count)

    # 3. Revenue growth consistency (Weight: 10)
    sg = float(company.sales_growth) if company.sales_growth else 12.0
    if sg >= 20.0:
        score_rev = 10.0
    elif sg >= 14.0:
        score_rev = 8.5
    elif sg >= 8.0:
        score_rev = 7.0
    elif sg >= 3.0:
        score_rev = 5.0
    elif sg >= 0.0:
        score_rev = 3.5
    else:
        score_rev = 2.0

    # 4. PAT growth and earnings quality (Weight: 10)
    pg = float(company.profit_growth) if company.profit_growth else 14.0
    if pg >= 22.0:
        score_pat = 10.0
    elif pg >= 15.0:
        score_pat = 8.5
    elif pg >= 8.0:
        score_pat = 7.0
    elif pg >= 0.0:
        score_pat = 5.0
    else:
        score_pat = 2.0

    # 5. Operating cash flow and free cash flow (Weight: 10)
    cf_records = company.cash_flows.all() if hasattr(company, 'cash_flows') else []
    if cf_records.exists():
        pos_cf = cf_records.filter(operating_cash__gt=0).count()
        ratio = pos_cf / cf_records.count() if cf_records.count() > 0 else 0.8
        score_cf = round(ratio * 10.0, 1)
    else:
        score_cf = 9.0 if (company.profit_growth and float(company.profit_growth) >= 10.0) else 7.5

    # 6. Return on equity and return on capital (Weight: 10)
    roe = float(company.roe) if company.roe else 15.0
    roce = float(company.roce) if company.roce else 16.0
    avg_ret = (roe + roce) / 2.0
    if avg_ret >= 22.0:
        score_ret = 10.0
    elif avg_ret >= 17.0:
        score_ret = 8.5
    elif avg_ret >= 12.0:
        score_ret = 7.0
    elif avg_ret >= 8.0:
        score_ret = 5.0
    else:
        score_ret = 3.0

    # 7. Debt and balance-sheet strength (Weight: 10)
    debt = float(company.debt) if company.debt else 0.0
    cash = float(company.cash) if company.cash else 0.0
    mcap = float(company.market_cap) if company.market_cap and company.market_cap > 0 else 5000.0
    net_debt = debt - cash
    if net_debt <= 0:
        score_bs = 10.0  # Zero Debt / Net Cash
    else:
        d_ratio = debt / mcap
        if d_ratio <= 0.15:
            score_bs = 8.5
        elif d_ratio <= 0.35:
            score_bs = 7.0
        elif d_ratio <= 0.60:
            score_bs = 5.0
        else:
            score_bs = 3.0

    # 8. Competitive advantage and market position (Weight: 10)
    if mcap >= 50000.0 and roce >= 15.0:
        score_moat = 10.0
    elif mcap >= 15000.0:
        score_moat = 8.5
    elif roe >= 18.0:
        score_moat = 8.0
    else:
        score_moat = 6.5

    # 9. Capital allocation and project execution (Weight: 10)
    if delayed_count == 0 and roce >= 15.0:
        score_cap_alloc = 10.0
    elif delayed_count <= 1:
        score_cap_alloc = 8.0
    elif delayed_count <= 2:
        score_cap_alloc = 6.5
    else:
        score_cap_alloc = 4.5

    # 10. Future growth opportunities (Weight: 5)
    growth_sectors = ['technology', 'healthcare', 'consumer', 'industrials', 'infrastructure', 'renewable']
    sec = (company.sector or '').lower()
    ind = (company.industry or '').lower()
    if any(s in sec or s in ind for s in growth_sectors):
        score_growth = 4.5 if sg >= 12.0 else 4.0
    else:
        score_growth = 3.5

    # 11. Corporate governance and shareholder treatment (Weight: 5)
    prom_h = float(company.promoter_holding) if company.promoter_holding else 50.0
    div_y = float(company.dividend_yield) if company.dividend_yield else 0.5
    if prom_h >= 50.0 and div_y > 0.2:
        score_gov = 5.0
    elif prom_h >= 40.0:
        score_gov = 4.0
    else:
        score_gov = 3.0

    total_score = round(
        score_mgmt + score_sector_kpi + score_rev + score_pat + score_cf + score_ret +
        score_bs + score_moat + score_cap_alloc + score_growth + score_gov,
        1
    )
    final_score_int = int(round(total_score))

    breakdown = {
        'management_delivery': {'weight': 10, 'score': score_mgmt, 'label': 'Management integrity and guidance delivery'},
        'sector_core_kpi': {'weight': 10, 'score': score_sector_kpi, 'label': f'Sector Core KPI delivery ({kpi_name})', 'kpi': kpi_name, 'sector': sector_name},
        'revenue_growth': {'weight': 10, 'score': score_rev, 'label': 'Revenue growth consistency'},
        'pat_growth': {'weight': 10, 'score': score_pat, 'label': 'PAT growth and earnings quality'},
        'cash_flow': {'weight': 10, 'score': score_cf, 'label': 'Operating cash flow and free cash flow'},
        'roe_roce': {'weight': 10, 'score': score_ret, 'label': 'Return on equity and return on capital'},
        'balance_sheet': {'weight': 10, 'score': score_bs, 'label': 'Debt and balance-sheet strength'},
        'competitive_advantage': {'weight': 10, 'score': score_moat, 'label': 'Competitive advantage and market position'},
        'capital_allocation': {'weight': 10, 'score': score_cap_alloc, 'label': 'Capital allocation and project execution'},
        'growth_opportunities': {'weight': 5, 'score': score_growth, 'label': 'Future growth opportunities'},
        'governance': {'weight': 5, 'score': score_gov, 'label': 'Corporate governance and shareholder treatment'},
        'total': {'weight': 100, 'score': total_score, 'overall_int': final_score_int}
    }

    return {
        'score_mgmt_delivery': score_mgmt,
        'score_sector_kpi': score_sector_kpi,
        'score_revenue_growth': score_rev,
        'score_pat_growth': score_pat,
        'score_cash_flow': score_cf,
        'score_roe_roce': score_ret,
        'score_balance_sheet': score_bs,
        'score_competitive_advantage': score_moat,
        'score_capital_allocation': score_cap_alloc,
        'score_growth_opportunities': score_growth,
        'score_governance': score_gov,
        'total_score': total_score,
        'overall_score_int': final_score_int,
        'breakdown': breakdown,
    }
