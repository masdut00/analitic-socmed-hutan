"""
Script untuk mengonversi Draf Laporan Analitis WSMA menjadi dokumen PDF formal dan rapi
menggunakan pustaka ReportLab sesuai format akademik UPH.
"""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))
        
        # Header (kecuali halaman 1)
        if self._pageNumber > 1:
            self.drawString(1.8 * cm, 28.5 * cm, "WSMA UAS K01: Laporan Analitik Karhutla Kalimantan (YouTube Opini)")
            self.setStrokeColor(colors.HexColor("#E2E8F0"))
            self.setLineWidth(0.5)
            self.line(1.8 * cm, 28.3 * cm, 19.2 * cm, 28.3 * cm)

        # Footer (semua halaman)
        footer_text = f"Halaman {self._pageNumber} dari {page_count}"
        self.drawRightString(19.2 * cm, 1.2 * cm, footer_text)
        self.drawString(1.8 * cm, 1.2 * cm, "Program Studi Sistem Informasi — Universitas Pelita Harapan (2026)")
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(1.8 * cm, 1.5 * cm, 19.2 * cm, 1.5 * cm)
        
        self.restoreState()

def generate_report_pdf(output_pdf: Path):
    doc = SimpleDocTemplate(
        str(output_pdf),
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=2.0 * cm,
        bottomMargin=2.0 * cm
    )
    
    styles = getSampleStyleSheet()
    
    NAVY = colors.HexColor("#1A365D")
    SLATE = colors.HexColor("#2D3748")
    LIGHT_BG = colors.HexColor("#F7FAFC")
    BORDER_COLOR = colors.HexColor("#CBD5E0")
    ACCENT_BLUE = colors.HexColor("#2B6CB0")
    MUTED_GRAY = colors.HexColor("#4A5568")
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=NAVY,
        alignment=1,
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=SLATE,
        alignment=1,
        spaceAfter=10
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=NAVY,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=ACCENT_BLUE,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=SLATE,
        spaceAfter=6
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=13,
        textColor=NAVY
    )

    story = []
    
    # Judul Dokumen
    story.append(Paragraph("LAPORAN ANALITIK PROYEK UAS: WEB AND SOCIAL MEDIA ANALYTICS", title_style))
    story.append(Paragraph("<b>ANALISIS KOMPUTASIONAL OPINI PUBLIK YOUTUBE TERHADAP BENCANA KARHUTLA KALIMANTAN MENGGUNAKAN DUAL ANALYTICS</b><br/>Program Studi Sistem Informasi — Universitas Pelita Harapan | Dosen: Theodorus Pratama, S.Kom., M.Kom.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=8))
    
    # Identitas Tim
    identitas_data = [
        [Paragraph("<b>Kelompok & Tim</b>", body_style), Paragraph("<b>Kelompok 01 (WSMA_UAS_K01)</b>", body_style)],
        [Paragraph("<b>Susunan Anggota</b>", body_style), Paragraph(
            "• <b>Data Engineer</b>: [Nama Anggota 1 / 010822xxxx] (Scraping, sanitasi data, anonimisasi Salted SHA-256)<br/>"
            "• <b>Analyst</b>: [Nama Anggota 2 / 010822xxxx] (Leksikon berbobot negasi, LDA Topic Modeling, validasi)<br/>"
            "• <b>Visualization Lead</b>: [Nama Anggota 3 / 010822xxxx] (Desain arsitektur metrik, dashboard Streamlit)<br/>"
            "• <b>Reporting Lead</b>: [Nama Anggota 4 / 010822xxxx] (Penyusunan laporan analitis, rekomendasi, slide)",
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
    story.append(Spacer(1, 8))
    
    # BAB 1: PENDAHULUAN
    story.append(Paragraph("BAB 1: PENDAHULUAN", h1_style))
    story.append(Paragraph("<b>1.1 Latar Belakang & Urgensi Fenomena</b>", h2_style))
    story.append(Paragraph(
        "Kebakaran hutan dan lahan (karhutla) di Kalimantan merupakan bencana tahunan berulang yang berdampak luas "
        "terhadap kesehatan publik (krisis ISPA akibat kabut asap), kelumpuhan proses belajar mengajar anak di sekolah, serta ancaman terhadap kepunahan Orangutan. "
        "Di platform YouTube, liputan video investigasi dari media massa terverifikasi (Kompas TV, Liputan6, CNN Indonesia, tvOne, Narasi) menjadi pusat perhatian netizen "
        "untuk meluapkan ekspresi kekecewaan, kritik terhadap lambannya pemadaman darat, hingga tuntutan sanksi pidana terhadap korporasi pembakar lahan. "
        "Melalui metode komputasional <i>Web and Social Media Analytics</i> (WSMA), percakapan tidak terstruktur ini dapat dibedah secara empiris.",
        body_style
    ))
    
    story.append(Paragraph("<b>1.2 Rumusan Masalah & Pertanyaan Analitik Inti</b>", h2_style))
    callout_data = [[
        Paragraph(
            "<b>Pertanyaan Analitik Utama:</b><br/>"
            "<i>\"Bagaimana persepsi dan sentimen publik di YouTube terhadap penanganan karhutla di Kalimantan, "
            "dan klaster topik permasalahan mana yang paling dominan memicu kemarahan serta keluhan mendesak masyarakat?\"</i>",
            callout_style
        )
    ]]
    t_callout = Table(callout_data, colWidths=[17.4 * cm])
    t_callout.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EBF8FF")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#3182CE")),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_callout)
    story.append(Spacer(1, 6))

    # BAB 2: METODOLOGI & PENGUMPULAN DATA
    story.append(Paragraph("BAB 2: METODOLOGI & PENGUMPULAN DATA", h1_style))
    story.append(Paragraph(
        "<b>2.1 Akuisisi & Preprocessing Data</b>: Pengumpulan data dilakukan secara otomatis terhadap 43 video berita YouTube dari 26 kanal bereputasi. "
        "Dataset dikunci pada volume <b>2.920 komentar unik</b> (0 duplikasi berdasarkan <code>comment_id</code>). "
        "Tahap preprocessing mencakup: pembersihan regex karakter non-alfanumerik, reduksi pemanjangan kata emosional, konversi kata gaul/slang bahasa Indonesia, "
        "serta penerapan <b>Salted SHA-256</b> (<code>USER_xxxx</code>) untuk menjamin perlindungan privasi netizen.",
        body_style
    ))
    
    # Kamus Data Table
    story.append(Paragraph("<b>2.2 Kamus Data Ringkas (Data Dictionary)</b>", h2_style))
    dict_table_data = [
        [Paragraph("<b>Nama Kolom</b>", body_style), Paragraph("<b>Tipe</b>", body_style), Paragraph("<b>Deskripsi Singkat & Sampel Nilai</b>", body_style)],
        [Paragraph("<code>comment_id</code>", body_style), Paragraph("String", body_style), Paragraph("ID unik komentar resmi dari YouTube platform", body_style)],
        [Paragraph("<code>user_hash</code>", body_style), Paragraph("String", body_style), Paragraph("Identitas pengguna yang disamarkan (Salted SHA-256)", body_style)],
        [Paragraph("<code>text_clean</code>", body_style), Paragraph("String", body_style), Paragraph("Teks setelah normalisasi slang dan pembersihan regex", body_style)],
        [Paragraph("<code>like_count</code>", body_style), Paragraph("Integer", body_style), Paragraph("Jumlah suka (thumbs up) yang didapatkan komentar", body_style)],
        [Paragraph("<code>sentiment</code>", body_style), Paragraph("String", body_style), Paragraph("Label sentimen hasil analisis leksikon negasi", body_style)],
        [Paragraph("<code>dominant_topic</code>", body_style), Paragraph("String", body_style), Paragraph("Nama klaster isu hasil model pemodelan topik LDA", body_style)]
    ]
    t_dict = Table(dict_table_data, colWidths=[3.2 * cm, 1.8 * cm, 12.4 * cm])
    t_dict.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EDF2F7")),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_dict)
    story.append(Spacer(1, 8))

    # BAB 3: EDA
    story.append(Paragraph("BAB 3: EXPLORATORY DATA ANALYSIS (EDA)", h1_style))
    story.append(Paragraph(
        "Koleksi 2.920 komentar terdistribusi seimbang dari kanal berita nasional terkemuka: Liputan6 (17,5%), Kompas TV (16,7%), CNN Indonesia (14,2%), dan kanal kreator independen (~13%). "
        "Rata-rata panjang komentar adalah 14,2 kata. Analisis keterlibatan menemukan bahwa komentar yang mendapatkan <i>likes</i> tertinggi (>1.200 likes) "
        "terkonsentrasi pada seruan perlindungan satwa orangutan dan kecaman keras atas lambannya sanksi pidana terhadap korporasi sawit.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # BAB 4: PENERAPAN DUA TEKNIK ANALISIS INTI
    story.append(Paragraph("BAB 4: PENERAPAN DUA TEKNIK ANALISIS INTI", h1_style))
    story.append(Paragraph("<b>4.1 Distribusi Sentimen Publik & Pemodelan Topik LDA</b>", h2_style))
    story.append(Paragraph(
        "• <b>Teknik 1 (Sentiment Analysis)</b>: Menerapkan kamus leksikon bahasa Indonesia dengan <i>Negation Handling Rule</i>. "
        "Hasil klasifikasi: <b>Netral 71,85%</b> (2.098 komentar), <b>Positif 17,29%</b> (505 komentar), dan <b>Negatif 10,86%</b> (317 komentar). "
        "Validasi manual uji petik 50 sampel menunjukkan akurasi 86,0%.<br/>"
        "• <b>Teknik 2 (Topic Modeling LDA)</b>: Membagi diskursus publik ke dalam 4 klaster laten tematik optimal ($K=4$).",
        body_style
    ))
    
    # Cross Analysis Table
    story.append(Paragraph("<b>4.2 Matriks Temuan Silang (Cross-Analysis Sentimen vs Topik)</b>", h2_style))
    cross_table_data = [
        [Paragraph("<b>Klaster Topik Dominan (LDA)</b>", body_style), Paragraph("<b>Negatif</b>", body_style), Paragraph("<b>Netral</b>", body_style), Paragraph("<b>Positif</b>", body_style), Paragraph("<b>Total</b>", body_style), Paragraph("<b>% Negatif</b>", body_style)],
        [Paragraph("Topik 1: Ekspansi Sawit & Pembakaran Lahan", body_style), Paragraph("71", body_style), Paragraph("753", body_style), Paragraph("50", body_style), Paragraph("874", body_style), Paragraph("8,12%", body_style)],
        [Paragraph("Topik 2: Dampak Kabut Asap & Krisis ISPA", body_style), Paragraph("<b>177</b>", body_style), Paragraph("493", body_style), Paragraph("70", body_style), Paragraph("740", body_style), Paragraph("<b>23,92%</b>", body_style)],
        [Paragraph("Topik 3: Konservasi Satwa Liar & Orangutan", body_style), Paragraph("54", body_style), Paragraph("497", body_style), Paragraph("80", body_style), Paragraph("631", body_style), Paragraph("8,56%", body_style)],
        [Paragraph("Topik 4: Kritik Respons Pemerintah & Hukum", body_style), Paragraph("15", body_style), Paragraph("355", body_style), Paragraph("305", body_style), Paragraph("675", body_style), Paragraph("2,22%", body_style)],
        [Paragraph("<b>Total Seluruh Dataset</b>", body_style), Paragraph("<b>317</b>", body_style), Paragraph("<b>2.098</b>", body_style), Paragraph("<b>505</b>", body_style), Paragraph("<b>2.920</b>", body_style), Paragraph("<b>10,86%</b>", body_style)],
    ]
    t_cross = Table(cross_table_data, colWidths=[6.4 * cm, 1.8 * cm, 1.8 * cm, 1.8 * cm, 2.0 * cm, 2.6 * cm])
    t_cross.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EDF2F7")),
        ('BACKGROUND', (0,2), (-1,2), colors.HexColor("#FFF5F5")), # Highlight row Topik 2
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_cross)
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<i>Temuan Kunci:</i> Topik 2 (Kabut Asap & Krisis ISPA) menyumbang 177 komentar negatif (rasio 23,92%), "
        "yang merepresentasikan 55,8% dari total seluruh komentar negatif yang ada pada dataset. "
        "Hal ini membuktikan penderitaan fisik anak-anak dan kelumpuhan sekolah adalah pemicu kemarahan publik terbesar.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # BAB 5: DASHBOARD & REKOMENDASI
    story.append(Paragraph("BAB 5: DASHBOARD INTERAKTIF & ACTIONABLE INSIGHTS", h1_style))
    story.append(Paragraph(
        "<b>5.1 Dashboard Streamlit</b>: Aplikasi satu halaman menyajikan 5 kartu KPI metrik, donat sentimen, visualisasi silang topik vs sentimen, "
        "fitur penelusuran kata kunci komentar real-time, serta opsi unduh data filter CSV.<br/>"
        "<b>5.2 Tiga Rekomendasi Aksi Strategis Berbasis Data:</b><br/>"
        "1. <b>Prioritas Penanganan Medis (BPBD & Dinkes)</b>: Mengaktifkan posko oksigen gratis dan membagikan masker respirator N95 di sekolah/pemukiman saat ISPU Tidak Sehat.<br/>"
        "2. <b>Transparansi Audit Konsesi (KLHK & Satgas Gakkum)</b>: Merilis secara publik status penyidikan dan sanksi denda pemulihan terhadap perusahaan sawit pembakar lahan.<br/>"
        "3. <b>Kolaborasi Penyelamatan Satwa (Pemda & BKSDA)</b>: Bersinergi dengan pegiat konservasi satwa independen (BOSF/Kalaweit) untuk kanal aduan darurat satwa terdampak.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # BAB 6: KESIMPULAN & PEMBAGIAN KERJA
    story.append(Paragraph("BAB 6: KESIMPULAN & PEMBAGIAN KERJA", h1_style))
    story.append(Paragraph(
        "<b>6.1 Kesimpulan</b>: Riset ini secara komputasional menjawab pertanyaan analitik: sentimen netizen didominasi oleh netral (71,85%) dan positif apresiasi (17,29%), "
        "namun kemarahan terpusat secara signifikan pada isu ancaman kesehatan anak akibat kabut asap (23,92% negatif).<br/>"
        "<b>6.2 Keterbukaan GenAI</b>: AI digunakan sebatas asisten penataan kode Python dan estetika format. "
        "Seluruh intepretasi analitis, validasi data, dan rekomendasi disusun serta dipertanggungjawabkan penuh oleh tim mahasiswa.",
        body_style
    ))
    
    # Matriks Kontribusi
    contrib_data = [
        [Paragraph("<b>Nama Anggota Tim</b>", body_style), Paragraph("<b>Peran Utama</b>", body_style), Paragraph("<b>Kontribusi Utama</b>", body_style), Paragraph("<b>Porsi</b>", body_style)],
        [Paragraph("[Nama Anggota 1]", body_style), Paragraph("Data Engineer", body_style), Paragraph("Pipeline scraping YouTube, deduplikasi, sanitasi slang, hashing privasi", body_style), Paragraph("25%", body_style)],
        [Paragraph("[Nama Anggota 2]", body_style), Paragraph("Analyst", body_style), Paragraph("Implementasi leksikon negasi, LDA Topic Modeling, validasi 50 sampel", body_style), Paragraph("25%", body_style)],
        [Paragraph("[Nama Anggota 3]", body_style), Paragraph("Visualization Lead", body_style), Paragraph("Arsitektur metrik dashboard, visualisasi Altair, deployment Streamlit", body_style), Paragraph("25%", body_style)],
        [Paragraph("[Nama Anggota 4]", body_style), Paragraph("Reporting Lead", body_style), Paragraph("Penulisan draf laporan komprehensif, formulasi insight, slide presentasi", body_style), Paragraph("25%", body_style)],
    ]
    t_contrib = Table(contrib_data, colWidths=[3.2 * cm, 2.8 * cm, 9.4 * cm, 1.8 * cm])
    t_contrib.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#EDF2F7")),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_contrib)
    
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Laporan PDF berhasil dihasilkan: {output_pdf}")

if __name__ == "__main__":
    output_path = Path("docs/WSMA_UAS_K01_Laporan_Draf.pdf")
    generate_report_pdf(output_path)
