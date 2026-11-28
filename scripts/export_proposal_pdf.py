"""
Script untuk mengonversi Proposal WSMA menjadi dokumen PDF formal dan rapi
menggunakan pustaka ReportLab.
"""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm

def generate_proposal_pdf(output_pdf: Path):
    doc = SimpleDocTemplate(
        str(output_pdf),
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Palette
    NAVY = colors.HexColor("#1A365D")
    SLATE = colors.HexColor("#2D3748")
    LIGHT_BG = colors.HexColor("#F7FAFC")
    BORDER_COLOR = colors.HexColor("#CBD5E0")
    ACCENT_BLUE = colors.HexColor("#2B6CB0")
    
    # Custom Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=NAVY,
        alignment=1, # Center
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=13,
        textColor=SLATE,
        alignment=1,
        spaceAfter=10
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=NAVY,
        spaceBefore=8,
        spaceAfter=4
    )
    
    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=SLATE,
        spaceAfter=5
    )
    
    body_bold = ParagraphStyle(
        'BodyBold_Custom',
        parent=body_style,
        fontName='Helvetica-Bold'
    )
    
    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9.5,
        leading=13,
        textColor=NAVY
    )
    
    story = []
    
    # Header & Judul
    story.append(Paragraph("PROPOSAL PROYEK: WEB AND SOCIAL MEDIA ANALYTICS", title_style))
    story.append(Paragraph("Program Studi Sistem Informasi — Universitas Pelita Harapan<br/>Dosen Pengampu: Theodorus Pratama, S.Kom., M.Kom.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=8))
    
    # Bagian 1: Identitas
    story.append(Paragraph("I. IDENTITAS KELOMPOK & PEMBAGIAN PERAN", h1_style))
    identitas_data = [
        [Paragraph("<b>Tema Proyek</b>", body_style), Paragraph("Isu Publik & Lingkungan Hidup (Kebakaran Hutan Kalimantan)", body_style)],
        [Paragraph("<b>Judul Proyek</b>", body_style), Paragraph("Analisis Persepsi Publik dan Pemetaan Isu Terhadap Penanganan Kebakaran Hutan di Kalimantan Berdasarkan Komentar Video Berita YouTube", body_style)],
        [Paragraph("<b>Kelompok</b>", body_style), Paragraph("Kelompok 01 (WSMA_UAS_K01)", body_style)],
        [Paragraph("<b>Susunan Tim</b>", body_style), Paragraph(
            "• <b>Data Engineer</b>: [Nama Anggota 1 / NIM] (Scraping, sanitasi data, anonimisasi)<br/>"
            "• <b>Analyst</b>: [Nama Anggota 2 / NIM] (Pemodelan sentimen & Topic Modeling LDA)<br/>"
            "• <b>Visualization Lead</b>: [Nama Anggota 3 / NIM] (Desain & implementasi dashboard)<br/>"
            "• <b>Reporting Lead</b>: [Nama Anggota 4 / NIM] (Draf laporan, koordinasi, slide)",
            body_style
        )]
    ]
    t_id = Table(identitas_data, colWidths=[3.2 * cm, 14.2 * cm])
    t_id.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_id)
    story.append(Spacer(1, 6))
    
    # Bagian 2: Latar Belakang
    story.append(Paragraph("II. LATAR BELAKANG & URGENSI", h1_style))
    story.append(Paragraph(
        "Kebakaran hutan dan lahan (karhutla) di Kalimantan merupakan bencana tahunan berulang yang berdampak luas "
        "terhadap kesehatan warga (lonjakan ISPA akibat kabut asap), pendidikan anak sekolah yang diliburkan, serta kerugian ekonomi. "
        "Di platform YouTube, liputan video investigasi dari media massa nasional (Kompas TV, CNN Indonesia, tvOne, Metro TV) menjadi "
        "pusat perhatian netizen untuk mengekspresikan kritik, simpati, dan tuntutan penegakan hukum terhadap korporasi pembakar lahan. "
        "Analisis komputasional terhadap percakapan ini krusial untuk memetakan kepedulian publik dan mengevaluasi respons penanganan bencana.",
        body_style
    ))
    
    # Bagian 3: Pertanyaan Analitik
    story.append(Paragraph("III. PERTANYAAN ANALITIK UTAMA", h1_style))
    callout_data = [[
        Paragraph(
            "<b>Pertanyaan Inti:</b><br/>"
            "<i>\"Bagaimana persepsi dan sentimen publik di YouTube terhadap efektivitas penanganan kebakaran hutan di Kalimantan, "
            "serta apa saja klaster topik keluhan masyarakat yang paling mendesak untuk ditindaklanjuti?\"</i>",
            callout_style
        )
    ]]
    t_callout = Table(callout_data, colWidths=[17.4 * cm])
    t_callout.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EBF8FF")),
        ('BOX', (0,0), (-1,-1), 1, ACCENT_BLUE),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_callout)
    story.append(Spacer(1, 6))
    
    # Bagian 4: Rencana Sumber Data
    story.append(Paragraph("IV. RENCANA AKUISISI & SUMBER DATA", h1_style))
    story.append(Paragraph(
        "• <b>Platform & Format</b>: Komentar video YouTube berita resmi (Kompas TV, CNN Indonesia, tvOne, SindoNews, iNews).<br/>"
        "• <b>Status Sampel Data (Minggu 1)</b>: Telah berhasil diekstraksi sebanyak <b>600 entri komentar riil</b> "
        "dari 11 video berita dengan berkas terlampir <code>WSMA_UAS_K01_Dataset_Sample.csv</code>.<br/>"
        "• <b>Target Dataset Penuh (Minggu 2)</b>: Mengumpulkan ±5.000 komentar sebelum data dikunci untuk pembersihan.<br/>"
        "• <b>Etika & Anonimisasi</b>: Seluruh nama akun pengguna dienkripsi dengan <i>SHA-256 salted hash</i> (misal: <code>USER_7a9f...</code>) "
        "sehingga privasi data publik terjaga penuh sesuai regulasi etika penelitian.",
        body_style
    ))
    
    # Bagian 5: Dua Teknik Analisis
    story.append(Paragraph("V. RENCANA DUA TEKNIK ANALITIKA KOMPLEMENTER (MINGGU 3)", h1_style))
    teknik_data = [
        [
            Paragraph("<b>Teknik 1: Analisis Sentimen (NLP)</b>", body_bold),
            Paragraph("<b>Teknik 2: Pemodelan Topik (LDA / BERTopic)</b>", body_bold)
        ],
        [
            Paragraph(
                "• Mengklasifikasikan komentar menjadi 3 polaritas: Positif, Netral, dan Negatif.<br/>"
                "• Mengukur tingkat kepuasan publik terhadap kecepatan aksi tim pemadam karhutla.<br/>"
                "• <b>Validasi</b>: Manual spot-check terhadap 50 sampel acak untuk menguji kewajaran konteks sarkasme lokal.",
                body_style
            ),
            Paragraph(
                "• Mengekstraksi tema laten perbincangan (isu kabut asap sekolah, kritik korporasi sawit, kinerja aparat).<br/>"
                "• Menghubungkan klaster topik dengan sentimen negatif.<br/>"
                "• <b>Validasi</b>: Evaluasi statistik <i>Coherence Score (C_v)</i> untuk menentukan jumlah topik optimal.",
                body_style
            )
        ]
    ]
    t_tek = Table(teknik_data, colWidths=[8.7 * cm, 8.7 * cm])
    t_tek.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EDF2F7")),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_tek)
    story.append(Spacer(1, 6))
    
    # Bagian 6: Ekspektasi Luaran
    story.append(Paragraph("VI. EKSPEKTASI LUARAN & MANFAAT PRAKTIS", h1_style))
    story.append(Paragraph(
        "1. <b>Dashboard Interaktif (Minggu 4)</b>: Satu halaman (Streamlit/Looker Studio) yang memuat 4–6 metrik kunci (rasio sentimen harian, wordcloud per klaster topik, dan rasio keterlibatan netizen).<br/>"
        "2. <b>Actionable Insights</b>: Minimal 3 rekomendasi berbasis bukti empiris data untuk lembaga terkait (BPBD/KLHK) mengenai prioritas mitigasi darurat kabut asap masyarakat.",
        body_style
    ))
    
    doc.build(story)
    print(f"[SUCCESS] Proposal PDF berhasil dibuat di: {output_pdf.resolve()}")

if __name__ == "__main__":
    out_dir = Path("docs")
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = out_dir / "WSMA_UAS_K01_Proposal.pdf"
    generate_proposal_pdf(pdf_path)
