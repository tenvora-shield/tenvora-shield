import io
from datetime import datetime
from typing import Any, Dict
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


class TenvoraPDFGenerator:
    """
    Generates an Executive Cybersecurity & Quantum Readiness PDF Report
    for TENVORA SHIELD using ReportLab.
    """

    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.brand_primary = colors.HexColor("#0F172A")  # Deep Slate Navy
        self.brand_accent = colors.HexColor("#0284C7")   # Cyber Blue
        self.light_bg = colors.HexColor("#F8FAFC")

        self.title_style = ParagraphStyle(
            "TenvoraTitle",
            parent=self.styles["Heading1"],
            fontSize=22,
            textColor=self.brand_primary,
            spaceAfter=6,
        )
        self.subtitle_style = ParagraphStyle(
            "TenvoraSubtitle",
            parent=self.styles["Normal"],
            fontSize=10,
            textColor=colors.HexColor("#475569"),
            spaceAfter=16,
        )
        self.section_style = ParagraphStyle(
            "TenvoraSection",
            parent=self.styles["Heading2"],
            fontSize=14,
            textColor=self.brand_accent,
            spaceBefore=14,
            spaceAfter=8,
        )
        self.body_style = ParagraphStyle(
            "TenvoraBody",
            parent=self.styles["Normal"],
            fontSize=10,
            leading=14,
            textColor=colors.HexColor("#1E293B"),
        )
        self.code_style = ParagraphStyle(
            "TenvoraCode",
            parent=self.styles["Code"],
            fontSize=8.5,
            leading=11,
            backColor=colors.HexColor("#F1F5F9"),
            borderPadding=6,
            textColor=colors.HexColor("#0F172A"),
        )

    def generate_report_bytes(
        self, scan_data: Dict[str, Any], ai_data: Dict[str, Any]
    ) -> bytes:
        """
        Builds the complete PDF report in memory and returns raw PDF bytes
        (ready for Streamlit download or file saving).
        """
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            rightMargin=0.75 * inch,
            leftMargin=0.75 * inch,
            topMargin=0.75 * inch,
            bottomMargin=0.75 * inch,
        )

        elements = []
        target = scan_data.get("target", "Unknown Target")
        weakness = scan_data.get("weakness_finder", {})
        quantum = scan_data.get("quantum_readiness_audit", {})
        forecast = ai_data.get("ai_threat_forecast", {})
        repairs = ai_data.get("verified_repairs", [])
        verification_status = ai_data.get("verification_status", "UNVERIFIED")

        # 1. Header Banner
        elements.append(Paragraph("TENVORA SHIELD", self.title_style))
        elements.append(
            Paragraph(
                f"Executive AI Cybersecurity & Quantum Readiness Report | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                self.subtitle_style,
            )
        )

        # 2. Executive Summary Table
        elements.append(Paragraph("1. Executive Summary", self.section_style))
        summary_data = [
            ["Target Website", target],
            ["Security Posture Score", f"{weakness.get('security_score', 0)} / 100"],
            ["Overall AI Risk Level", forecast.get("overall_risk_level", "N/A")],
            ["Quantum Readiness", quantum.get("quantum_status", "N/A")],
            ["Repair Verification", verification_status],
        ]
        summary_table = Table(summary_data, colWidths=[2.2 * inch, 4.5 * inch])
        summary_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (0, -1), self.light_bg),
                ("TEXTCOLOR", (0, 0), (0, -1), self.brand_primary),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("PADDING", (0, 0), (-1, -1), 8),
            ])
        )
        elements.append(summary_table)
        elements.append(Spacer(1, 12))

        # 3. Quantum Readiness Audit
        elements.append(Paragraph("2. Quantum Readiness Audit", self.section_style))
        elements.append(
            Paragraph(
                f"<b>TLS Protocol:</b> {quantum.get('tls_version', 'N/A')} | "
                f"<b>Cipher Suite:</b> {quantum.get('cipher_suite', 'N/A')} ({quantum.get('key_bits', 0)}-bit)",
                self.body_style,
            )
        )
        elements.append(Spacer(1, 4))
        elements.append(
            Paragraph(
                f"<b>Recommendation:</b> {quantum.get('quantum_remediation', 'N/A')}",
                self.body_style,
            )
        )

        # 4. Weakness Finder Results
        elements.append(Paragraph("3. Detected Vulnerabilities", self.section_style))
        vulns = weakness.get("vulnerabilities", [])
        if not vulns:
            elements.append(
                Paragraph("No critical HTTP header weaknesses detected.", self.body_style)
            )
        else:
            vuln_table_data = [["Severity", "Issue Detected", "Recommended Action"]]
            for v in vulns:
                vuln_table_data.append([
                    v.get("severity", "Low"),
                    Paragraph(v.get("issue", ""), self.body_style),
                    Paragraph(v.get("remediation", ""), self.body_style),
                ])

            vuln_table = Table(
                vuln_table_data, colWidths=[1.0 * inch, 2.5 * inch, 3.2 * inch]
            )
            vuln_table.setStyle(
                TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), self.brand_primary),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 9),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 6),
                ])
            )
            elements.append(vuln_table)

        # 5. AI Threat Forecaster
        elements.append(
            Paragraph("4. AI Threat Forecaster (Next 30–90 Days)", self.section_style)
        )
        predictions = forecast.get("predicted_attacks", [])
        if not predictions:
            elements.append(
                Paragraph("No immediate high-probability threat vectors forecasted.", self.body_style)
            )
        else:
            for p in predictions:
                elements.append(
                    Paragraph(
                        f"• <b>{p.get('attack_type')}</b> ({p.get('likelihood_percentage')}% Likelihood - {p.get('timeline')}): {p.get('impact_summary')}",
                        self.body_style,
                    )
                )
                elements.append(Spacer(1, 4))

        # 6. Verified Repair Engine Patches
        elements.append(
            Paragraph("5. Verified Repair Engine (Server Patches)", self.section_style)
        )
        if not repairs:
            elements.append(
                Paragraph("No automated configuration patches required.", self.body_style)
            )
        else:
            for r in repairs:
                elements.append(
                    Paragraph(f"<b>Fix for: {r.get('vulnerability')}</b>", self.body_style)
                )
                elements.append(
                    Paragraph(r.get("explanation", ""), self.body_style)
                )
                elements.append(Spacer(1, 4))
                safe_code = r.get("server_config_code", "").replace("\n", "<br/>")
                elements.append(Paragraph(safe_code, self.code_style))
                elements.append(Spacer(1, 10))

        # Footer note
        elements.append(Spacer(1, 16))
        elements.append(
            Paragraph(
                "Confidential — Generated by TENVORA SHIELD AI Security Platform.",
                self.subtitle_style,
            )
        )

        doc.build(elements)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes
