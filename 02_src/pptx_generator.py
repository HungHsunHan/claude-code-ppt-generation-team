"""
PowerPoint簡報生成器
用於將Markdown分析結果轉換為專業PowerPoint簡報
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

class PPTXGenerator:
    def __init__(self):
        self.prs = Presentation()
        self.setup_slide_layout()
        
    def setup_slide_layout(self):
        """設定簡報基本格式"""
        # 設定簡報尺寸為16:9
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        
    def add_title_slide(self):
        """新增封面頁"""
        slide_layout = self.prs.slide_layouts[0]  # Title slide
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = "鴻海AI醫療機器人技術發展與應用成果"
        subtitle.text = "從智慧決策到具身行動的醫療革新\\n\\n技術研討會議成果報告"
        
        # 設定字體格式
        self._format_title(title, 44)
        self._format_subtitle(subtitle, 20)
        
    def add_overview_slide(self):
        """數位健康生態系統總覽"""
        slide_layout = self.prs.slide_layouts[1]  # Title and Content
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "數位健康頂層生態架構 - CoDoctor AI 平台"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "核心技術組件"
        
        # 添加內容項目
        items = [
            "CoDoctor AI 產品系列",
            "• CoDoctor Home: 家用醫療診斷平台",
            "• CoDoctor Pro: 專業醫療診斷設備",
            "• CoDoctor Life: 行動式健康監測設備",
            "• CoDoctor Eye: 眼科專用診斷系統",
            "",
            "醫療服務整合架構",
            "• 患者為中心：院內院外應用場域整合",
            "• 雲端運算：ECG心電圖、多模態醫學模型",
            "• 遠距照護中心：Telemedicine即時諮詢",
            "",
            "AI技術應用層面", 
            "• 心電圖分析：3導程與12導程自動判讀",
            "• 影像診斷：OCT光學同調斷層掃描",
            "• 多模態醫學：聲音、影像、生理數據整合"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_strategy_slide(self):
        """AI技術發展策略框架"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "AI、機器人與數位孿生賦能智慧醫院"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "核心技術平台整合"
        
        items = [
            "人工智慧輔助診斷平台 (CoDoctor AI)",
            "• 平台：DGX™ 高效能運算平台",
            "• 應用：心電圖判讀、影像診斷、預測性分析",
            "",
            "精準醫療數位孿生應用",
            "• 平台：OVX™ 數位孿生技術",
            "• 功能：乳癌早期篩檢、非侵入式診斷",
            "",
            "護理協作機器人",
            "• 平台：Jetson AGX Orin™ 邊緣運算",
            "• 應用：護理站自動化、藥物配送、患者照護",
            "",
            "合作醫療機構",
            "• 台中榮民總醫院、新光醫院、林口長庚醫院",
            "• 質量監測改善、乳癌早期篩檢、護理自動化"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_product_roadmap_slide(self):
        """AMR機器人產品路線圖"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "AMR自主式機器人產品開發路線圖"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "技術發展策略框架"
        
        items = [
            "第一階段：基礎工序自動化",
            "• 工業機器人：製造業標準化作業",
            "• 放射性/化療藥物調劑：危險物質處理自動化",
            "",
            "第二階段：移動式服務機器人", 
            "• 農業/倉儲機器人：環境適應能力",
            "• 自主移動運輸機器人：物流配送自動化",
            "",
            "第三階段：複雜互動機器人",
            "• 醫療協作機器人：醫療專業協助",
            "• 自主移動式護理車：病患照護自動化",
            "• 照護/陪伴機器人：社交互動功能",
            "",
            "核心挑戰與發展策略",
            "• 從邏輯決策導向轉向情感理解導向",
            "• 從受控環境轉向開放環境適應"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_physical_ai_slide(self):
        """Physical AI 技術架構"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "實體AI與真實世界機器人應用整合"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "三大技術支柱"
        
        items = [
            "機器人智能操作訓練算力中心 FoxBrain",
            "• 運算能力：120張H100 GPU",
            "• 資料中心：Hon Hai Data Center",
            "• 功能：大規模機器人AI模型訓練",
            "",
            "數位孿生域模擬測試環境",
            "• 平台：Omniverse™ + OVX™ NVIDIA",
            "• 功能：虛擬環境建模、物理定律模擬",
            "",
            "邊緣運算物理機器人部署",
            "• 平台：Jetson AGX Orin™ NVIDIA", 
            "• 功能：即時決策、環境感知、自主操作",
            "",
            "技術整合流程",
            "• FoxBrain訓練 → Omniverse測試 → Edge部署",
            "• HIS系統整合：醫療資訊系統無縫銜接"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_ai_agent_slide(self):
        """AI Agent 驅動架構"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "AI Agent 驅動的 Physical AI 架構"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "三層式技術架構"
        
        items = [
            "第一層：AI Agent 智慧層",
            "• 多模態識別：空間、音訊、影像、文字感知",
            "• 任務協調度與驗證：4個專業級套件",
            "",
            "第二層：專業AI Agent群組",
            "• 情境理解Agent：融合多模態感知",
            "• 任務調節Agent：分配與協調各項任務", 
            "• 數位教育Agent：情境式健康指導",
            "• 自動優化Agent：優化行動邏輯",
            "",
            "第三層：Physical AI 執行層",
            "• 語音互動：ASR、NLP、TTS技術整合",
            "• 藥物運送：自動完成醫療物資配送",
            "• 環境學習：AMR整合現場資料優化",
            "• 感測整合：視覺、聽覺、觸覺融合",
            "",
            "技術特色：端到端智慧決策與適應性學習"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_nurabot_benefits_slide(self):
        """Nurabot 效益分析"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "Nurabot 護理機器人效益量化分析"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "任務自動化效益"
        
        items = [
            "藥品檢驗運送自動化",
            "• 傳統：每日往返24次以上，約10,000步行走",
            "• 自動化：自主排程送達，節省2小時/天",
            "",
            "環境介紹與衛生教育",
            "• 傳統：7-10分鐘/病人 (10-15位/天)",
            "• 自動化：標準化介紹流程，節省2小時/天",
            "",
            "安全巡檢與監控",
            "• 傳統：10-20分鐘/次 (15-20次/天)",
            "• 自動化：語音播報+AI視覺警報，節省6小時/天",
            "",
            "綜合效益評估",
            "• 累計節省：每日約10小時護理人力",
            "• 實施規模：106個護理站、28個病房",
            "• 工作負擔：約70名人力/天的減輕效益"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_cooperation_slide(self):
        """醫療機構合作成果"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "醫療機構合作網絡與應用成果"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "合作醫院與專案成果"
        
        items = [
            "主要合作醫療機構",
            "• 台中榮民總醫院",
            "• 新光醫院、林口長庚醫院",
            "• 奇美醫院、高雄醫學大學附設醫院",
            "• 新北市立聯醫院、白沙屯慈普醫院",
            "",
            "實施應用專案",
            "• 心電圖智能判讀：提升診斷準確率",
            "• 乳癌早期篩檢：數位孿生技術應用",
            "• 護理自動化：減輕護理人員工作負擔",
            "• 非侵入式健檢：降低檢查風險",
            "",
            "技術驗證成果",
            "• 實地部署驗證：多家醫院實際應用",
            "• 效益評估：量化工作效率提升",
            "• 系統整合：與既有HIS系統無縫銜接"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def add_future_outlook_slide(self):
        """未來展望與總結"""
        slide_layout = self.prs.slide_layouts[1]
        slide = self.prs.slides.add_slide(slide_layout)
        
        title = slide.shapes.title
        title.text = "技術發展趨勢與未來展望"
        
        content = slide.placeholders[1]
        tf = content.text_frame
        tf.text = "核心競爭優勢與發展方向"
        
        items = [
            "技術整合優勢",
            "• AI + 機器人 + 數位孿生的協同效應",
            "• 從虛擬模擬到實體部署的完整生態",
            "• NVIDIA技術平台的深度整合",
            "",
            "市場擴展策略",
            "• 從醫療延伸至其他服務業應用",
            "• 規模化部署與商業模式創新",
            "• 產業合作生態系統建立",
            "",
            "未來發展重點",
            "• 持續技術創新：AI Agent協作機制優化",
            "• 應用場景擴展：更多專業領域導入",
            "• 效益提升：量化ROI與服務品質改善",
            "",
            "總結：實現從智慧決策到具身行動的技術突破",
            "建立端到端解決方案與差異化競爭優勢"
        ]
        
        for item in items[1:]:
            p = tf.add_paragraph()
            p.text = item
            p.level = 1 if item.startswith("•") else 0
            
        self._format_content(content)
        
    def _format_title(self, title_shape, font_size=36):
        """格式化標題"""
        title_shape.text_frame.paragraphs[0].font.size = Pt(font_size)
        title_shape.text_frame.paragraphs[0].font.bold = True
        title_shape.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
        
    def _format_subtitle(self, subtitle_shape, font_size=18):
        """格式化副標題"""
        for paragraph in subtitle_shape.text_frame.paragraphs:
            paragraph.font.size = Pt(font_size)
            paragraph.font.color.rgb = RGBColor(52, 73, 94)
            
    def _format_content(self, content_shape):
        """格式化內容"""
        for paragraph in content_shape.text_frame.paragraphs:
            paragraph.font.size = Pt(16)
            paragraph.font.color.rgb = RGBColor(44, 62, 80)
            if paragraph.level == 0:
                paragraph.font.bold = True
                paragraph.font.size = Pt(18)
                paragraph.font.color.rgb = RGBColor(41, 128, 185)
                
    def generate_presentation(self, output_path):
        """生成完整簡報"""
        # 添加所有投影片
        self.add_title_slide()
        self.add_overview_slide() 
        self.add_strategy_slide()
        self.add_product_roadmap_slide()
        self.add_physical_ai_slide()
        self.add_ai_agent_slide()
        self.add_nurabot_benefits_slide()
        self.add_cooperation_slide()
        self.add_future_outlook_slide()
        
        # 儲存簡報
        self.prs.save(output_path)
        print(f"簡報已儲存至: {output_path}")

if __name__ == "__main__":
    generator = PPTXGenerator()
    output_file = "exhibition_summary_presentation.pptx"
    generator.generate_presentation(output_file)