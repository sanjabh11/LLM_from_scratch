"""Campaign configuration for CEIP LinkedIn outreach batches."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class CampaignConfig:
    campaign_id: str
    name: str
    priority: str
    search_query: str
    connection_templates: List[str]
    followup_templates: List[str]
    forbidden_claims: List[str]
    tone: str
    is_placeholder: bool = False


CAMPAIGNS: Dict[str, CampaignConfig] = {
    "1": CampaignConfig(
        campaign_id="1",
        name="Energy Consulting Firms",
        priority="HIGHEST",
        search_query=(
            '"Energy Analyst" OR "Energy Consultant" OR "Climate Analyst" '
            'AND (Dunsky OR ICF OR GLJ OR Navius OR Econoler OR "energy consulting") '
            'AND Canada site:linkedin.com/in/ OR site:linkedin.com/pub/'
        ),
        connection_templates=[
            (
                "Hi {FirstName}, saw your work on {specific}. I built a Canadian energy API "
                "(44 endpoints, AESO/IESO/ECCC data) at a fraction of Orennia's cost. "
                "Looking for analyst beta testers — connect?"
            ),
            (
                "Hi {FirstName}, great point in your post about {topic}. I've been building "
                "Canadian energy data tools for analysts — 44 API endpoints. "
                "Would love your feedback!"
            ),
            (
                "Hi {FirstName}, noticed we both work in Canadian energy analytics. "
                "I built an open API with AESO/IESO grid data — looking for 5 analyst "
                "beta testers who'll get free Pro access. Interested?"
            ),
        ],
        followup_templates=[
            (
                "Thanks for connecting, {FirstName}! Your work at {Company} on {topic} caught my eye.\n\n"
                "Quick question: how much time does your team spend pulling AESO/IESO data manually? "
                "I built an API with 44 endpoints covering Canadian grid data, emissions, and TIER credits "
                "— Python/Excel friendly.\n\n"
                "I'm offering free Pro access to 5 beta testers in exchange for feedback on data accuracy: "
                "https://canada-energy.netlify.app/api-docs\n\n"
                "What's your biggest data headache right now?"
            ),
            (
                "Appreciate the connection, {FirstName}! I noticed {Company} is doing interesting work on {topic}.\n\n"
                "I've been building a Canadian energy data platform — 44 API endpoints covering AESO pool price, "
                "IESO demand, emissions, provincial generation, and TIER credits. Similar data to Orennia but at "
                "$149/mo vs their $10-30K/yr.\n\n"
                "Would a quick 5-min walkthrough be useful? Here's the API docs: "
                "https://canada-energy.netlify.app/api-docs\n\n"
                "Curious what data sources your team relies on most?"
            ),
            (
                "Hey {FirstName}, no worries if you're swamped. Just wanted to share this quick comparison of "
                "CEIP vs. alternatives for Canadian energy data: https://canada-energy.netlify.app/compare\n\n"
                "The API is free to try for 30 days — no commitment. Let me know if I can help with anything!"
            ),
        ],
        forbidden_claims=["AI-powered", "live pricing", "used by consultants", "bill auditing"],
        tone="Value-first, beta-focused, honest early-stage",
    ),
    "2": CampaignConfig(
        campaign_id="2",
        name="Indigenous Energy Coordinators",
        priority="HIGH",
        search_query=(
            '"Energy Coordinator" OR "Clean Energy" OR "Community Energy" '
            'AND ("Indigenous" OR "First Nation" OR "Métis" OR "Inuit") AND Canada'
        ),
        connection_templates=[
            (
                "Hi {FirstName}, I'm building energy tracking tools designed for OCAP alignment. "
                "It's early stage — I'd love to learn from {community}'s experience with funder "
                "reporting. Would you be open to connecting?"
            ),
            (
                "Hi {FirstName}, noticed your {community}'s clean energy work. I'm building funder "
                "report templates for Wah-ila-toos/CERRC programs and need community input to get "
                "it right. Interested in shaping the tool?"
            ),
            (
                "Hi {FirstName}, fellow ICE Network follower here. I'm a developer building "
                "OCAP-aligned energy data tools — early stage, seeking one community to co-design "
                "with. Would love to exchange ideas!"
            ),
        ],
        followup_templates=[
            (
                "Thanks for connecting, {FirstName}! I have deep respect for the energy work "
                "happening at {community/org}.\n\n"
                "I'm a solo developer building what I hope will become Canada's first "
                "OCAP-aligned energy data platform. I've built the architecture — data residency "
                "controls, consent logging, funder report templates for Wah-ila-toos/CERRC/Northern "
                "REACHE — but I know real OCAP alignment requires community partnership to get right.\n\n"
                "Here's an early preview: https://canada-energy.netlify.app/funder-reporting\n\n"
                "I'm looking for ONE community willing to co-design the tool. Free access, direct "
                "developer support, and your feedback shapes what gets built. Would a 20-minute "
                "conversation be helpful?"
            ),
            (
                "Appreciate the connection, {FirstName}! Your leadership on {project/initiative} "
                "is inspiring.\n\n"
                "I'm a developer building an OCAP-aligned energy data platform. I've designed the "
                "architecture for data sovereignty (residency controls, access logging, "
                "nation-controlled configurations) but it's early-access — I need a community "
                "partner to harden it into something genuinely useful.\n\n"
                "I'm offering one community free access + direct developer support in exchange for "
                "shaping the product: https://canada-energy.netlify.app/sovereign-vault\n\n"
                "What are the biggest pain points your team faces with energy project data and "
                "funder reporting?"
            ),
        ],
        forbidden_claims=[
            "AI-powered",
            "live pricing",
            "used by consultants",
            "nation-held encryption keys",
            "full data sovereignty",
            "production-hardened OCAP vault",
        ],
        tone="Humble, collaborative, learning-oriented, co-design with community",
    ),
    "3": CampaignConfig(
        campaign_id="3",
        name="Municipal Sustainability Officers",
        priority="HIGH",
        search_query=(
            '("Sustainability" OR "Climate" OR "Environmental" OR "GHG") AND '
            '("Coordinator" OR "Director" OR "Manager" OR "Planner") AND '
            '("municipality" OR "county" OR "city of" OR "town of") AND Alberta'
        ),
        connection_templates=[
            (
                "Hi {FirstName}, saw {Municipality}'s climate action work. I built a free GHG "
                "baseline audit tool for Alberta municipalities — no RFP needed (under $75K). "
                "Would love to share it. Connect?"
            ),
            (
                "Hi {FirstName}, fellow MCCAC workshop attendee interest here. I've been building "
                "municipal climate reporting tools aligned with FCM requirements. Happy to share a "
                "free demo — connect?"
            ),
            (
                "Hi {FirstName}, noticed {Municipality}'s sustainability goals. I built climate "
                "tracking tools priced for sole-source procurement (<$75K NWPTA). No lengthy RFP. "
                "Would love to show you!"
            ),
        ],
        followup_templates=[
            (
                "Thanks for connecting, {FirstName}! Great to see {Municipality}'s commitment to "
                "climate action.\n\n"
                "I'd like to offer you a completely free Climate Baseline Audit — it takes about "
                "30 minutes and gives you a snapshot of your municipality's GHG profile, TIER "
                "credit opportunities, and grant eligibility (FCM, MCCAC).\n\n"
                "The tool is specifically designed for Alberta municipalities: "
                "https://canada-energy.netlify.app/municipal\n\n"
                "Two things that make it procurement-friendly:\n"
                "• Annual cost is $70,800 — below the NWPTA $75K sole-source threshold\n"
                "• Available through Canoe Procurement (application pending)\n\n"
                "Would a 30-minute walkthrough next week work? Happy to do it over Teams/Zoom."
            ),
            (
                "Appreciate the connection, {FirstName}! I know municipal budgets are tight, so "
                "I'll be direct.\n\n"
                "I built a climate reporting platform that auto-generates council-ready quarterly "
                "reports, tracks your TIER credits, and pre-fills FCM grant templates. It's priced "
                "at $70,800/yr — deliberately below the $75K NWPTA sole-source threshold so you "
                "don't need an RFP.\n\n"
                "Here's how it works in 3 steps: https://canada-energy.netlify.app/municipal\n\n"
                "Would you be open to a free 30-day baseline audit? No commitment — you keep the "
                "report either way."
            ),
        ],
        forbidden_claims=[
            "AI-powered",
            "live pricing",
            "used by consultants",
            "guaranteed grant approval",
            "procurement exemption guaranteed",
        ],
        tone="Practical, procurement-aware, value-first and concise",
    ),
    "4": CampaignConfig(
        campaign_id="4",
        name="Industrial TIER Compliance Managers",
        priority="MEDIUM",
        search_query=(
            '("Environmental" OR "Compliance" OR "Sustainability" OR "EHS" OR "Regulatory") AND '
            '("Manager" OR "Director" OR "Lead" OR "Engineer") AND '
            '("TIER" OR "carbon" OR "emissions" OR "GHG") AND Alberta'
        ),
        connection_templates=[
            (
                "Hi {FirstName}, the TIER fund-credit spread is ~$70/t (Alberta.ca confirmed). "
                "I built a free 3-pathway compliance calculator (fund vs market credits vs Direct "
                "Investment). Might be useful for {Company}?"
            ),
            (
                "Hi {FirstName}, saw {Company}'s sustainability work. With the new Direct "
                "Investment pathway under TIER, I built a compliance calculator comparing all 3 "
                "pathways. Happy to share — connect?"
            ),
            (
                "Hi {FirstName}, noticed your environmental compliance role at {Company}. I built "
                "a free TIER calculator showing fund ($95/t) vs market credits (~$25/t) vs Direct "
                "Investment. Worth a quick look?"
            ),
        ],
        followup_templates=[
            (
                "Thanks for connecting, {FirstName}! Your compliance work at {Company} is right "
                "in my wheelhouse.\n\n"
                "Quick question: is {Company} currently paying into the TIER fund at $95/tonne, "
                "or buying market credits?\n\n"
                "I ask because the spread right now is massive — EPC credits are trading around "
                "$25/t, meaning facilities can save ~$70/tonne by buying credits instead of paying "
                "the fund. For a facility emitting 100K tonnes, that's potentially $7M/year in savings.\n\n"
                "I built a calculator that models this exactly: "
                "https://canada-energy.netlify.app/roi-calculator\n\n"
                "It also covers the new Direct Investment pathway (Dec 2025 amendments). Would a "
                "15-minute walkthrough be useful?"
            ),
            (
                "Appreciate the connection, {FirstName}! I've been deep in the TIER compliance "
                "space and wanted to share a few data points:\n\n"
                "• Fund price: $95/t (Alberta.ca, May 2025)\n"
                "• Market EPC credits: ~$25/t (S&P Global, Q4 2025)\n"
                "• New Direct Investment pathway: capex can offset compliance obligations "
                "(standard expected early 2026)\n\n"
                "I built a calculator that models the optimal compliance pathway for each facility "
                "across all three options: https://canada-energy.netlify.app/roi-calculator\n\n"
                "For a facility with 20K tonnes exceedance, the spread between fund payment and "
                "market credits is $1.4M/yr. Worth exploring for {Company}?"
            ),
        ],
        forbidden_claims=[
            "AI-powered",
            "live pricing",
            "used by consultants",
            "guaranteed savings",
            "regulatory approval guaranteed",
        ],
        tone="Technical, ROI-focused, evidence-based, no hype",
    ),
    "5": CampaignConfig(
        campaign_id="5",
        name="Alberta Rate Watchdog Amplifiers",
        priority="LOW",
        search_query=(
            '("Real Estate Agent" OR "Realtor" OR "Property Manager" OR "Personal Finance") '
            'AND (Calgary OR Edmonton OR Alberta) AND (energy OR electricity OR utilities)'
        ),
        connection_templates=[
            (
                "Hi {FirstName}, love your Calgary real estate content. I built a free Alberta "
                "electricity rate comparison tool — helps buyers compare RoLR vs fixed rates "
                "before closing. Thought it might be useful!"
            ),
            (
                "Hi {FirstName}, great post on {financial topic}. I built a free Alberta "
                "electricity rate comparison tool that shows RoLR vs competitive retailer rates "
                "side-by-side. Might interest your Alberta audience!"
            ),
        ],
        followup_templates=[
            (
                "Thanks for connecting, {FirstName}!\n\n"
                "I built \"Alberta Rate Watchdog\" — a free tool that compares RoLR rates against "
                "competitive retailers and tracks AESO pool prices. It helps Albertans see whether "
                "they should switch electricity providers.\n\n"
                "I'm looking for a few Alberta realtors/influencers who'd be interested in sharing "
                "it with their audience. It's completely free: "
                "https://canada-energy.netlify.app/watchdog\n\n"
                "Would that be something you'd consider? Happy to answer any questions about how "
                "it works."
            ),
        ],
        forbidden_claims=[
            "AI-powered",
            "live pricing",
            "used by consultants",
            "bill auditing",
            "peak shaving alerts",
            "$500/year savings",
            "auto-generates reports",
        ],
        tone="Informational, trust-first, no over-promising, amplifier-focused",
    ),
}


def list_campaigns() -> List[CampaignConfig]:
    """Return campaigns ordered by id."""
    return [CAMPAIGNS[key] for key in sorted(CAMPAIGNS.keys(), key=int)]


def get_campaign(campaign_id: str) -> CampaignConfig:
    """Return a campaign and fail fast if it is still a placeholder."""
    config = CAMPAIGNS.get(campaign_id)
    if not config:
        supported = ", ".join(sorted(CAMPAIGNS.keys(), key=int))
        raise ValueError(f"Invalid campaign ID '{campaign_id}'. Use one of: {supported}.")
    if config.is_placeholder:
        raise ValueError(
            f"Campaign {campaign_id} is a placeholder. Add exact templates/search query "
            "from your playbook in scripts/campaigns.py before running this campaign."
        )
    return config
