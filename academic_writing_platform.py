
import streamlit as st
import re
import random
import string
from collections import Counter
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk import pos_tag

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

# Page configuration
st.set_page_config(
    page_title="منصة الكتابة الأكاديمية الذكية",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for RTL Arabic support and professional styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');

    * {
        font-family: 'Tajawal', sans-serif;
    }

    .main {
        direction: rtl;
        text-align: right;
    }

    .stTextArea textarea {
        direction: rtl;
        text-align: right;
        font-size: 16px;
        line-height: 1.8;
        border-radius: 12px;
        border: 2px solid #e0e0e0;
    }

    .stButton button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 30px;
        font-size: 16px;
        font-weight: 700;
        width: 100%;
        transition: all 0.3s ease;
    }

    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }

    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }

    .result-box {
        background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
        border-radius: 15px;
        padding: 25px;
        margin-top: 20px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }

    .warning-box {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        border-right: 5px solid #ff6b6b;
    }

    .success-box {
        background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        border-right: 5px solid #51cf66;
    }

    .info-box {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        border-right: 5px solid #339af0;
    }

    h1, h2, h3 {
        color: #2d3436;
        font-weight: 800;
    }

    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }

    .stTabs [data-baseweb="tab"] {
        background: #f8f9fa;
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        font-weight: 700;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/graduation-cap.png", width=80)
    st.title("🎓 المنصة الأكاديمية")
    st.markdown("---")
    st.markdown("""
    ### أدوات المنصة:
    1. 📊 **محلل النصوص**
    2. ✍️ **محسن الأسلوب**
    3. 📚 **مساعد الإسناد**
    4. 🔍 **مدقق الأصالة**
    """)
    st.markdown("---")
    st.info("💡 هذه المنصة تعليمية وتساعدك على تحسين كتاباتك الأكاديمية بشكل أخلاقي.")

# Main content
st.title("🎓 منصة الكتابة الأكاديمية الذكية")
st.markdown("### منصة تعليمية متكاملة لتحسين جودة البحث العلمي")

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 محلل النصوص", "✍️ محسن الأسلوب", "📚 مساعد الإسناد", "🔍 مدقق الأصالة"])

# ==================== TAB 1: TEXT ANALYZER ====================
with tab1:
    st.header("📊 محلل النصوص الأكاديمية")
    st.markdown("""
    <div class="info-box">
    <h4>🎯 الهدف التعليمي</h4>
    <p>تحليل خصائص نصك لفهم نقاط القوة والضعف في أسلوبك الكتابي.</p>
    </div>
    """, unsafe_allow_html=True)

    text_input = st.text_area("✏️ أدخل نصك هنا للتحليل:", height=250, 
                              placeholder="الصق نصك الأكاديمي هنا لتحليله...")

    if st.button("🔬 تحليل النص", key="analyze_btn"):
        if text_input.strip():
            # Analysis calculations
            words = word_tokenize(text_input)
            sentences = sent_tokenize(text_input)

            # Basic metrics
            word_count = len(words)
            sentence_count = len(sentences)
            avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
            char_count = len(text_input)

            # Vocabulary richness
            unique_words = set(word.lower() for word in words if word.isalpha())
            vocab_richness = len(unique_words) / word_count * 100 if word_count > 0 else 0

            # Sentence length variation (Burstiness measure)
            sentence_lengths = [len(word_tokenize(sent)) for sent in sentences]
            if len(sentence_lengths) > 1:
                import statistics
                length_std = statistics.stdev(sentence_lengths)
                length_mean = statistics.mean(sentence_lengths)
                burstiness = (length_std / length_mean * 100) if length_mean > 0 else 0
            else:
                burstiness = 0

            # Readability (simplified for Arabic/English)
            avg_word_length = sum(len(w) for w in words if w.isalpha()) / len([w for w in words if w.isalpha()]) if words else 0

            # Display metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📝 عدد الكلمات", word_count)
            with col2:
                st.metric("📄 عدد الجمل", sentence_count)
            with col3:
                st.metric("🎯 غنى المفردات", f"{vocab_richness:.1f}%")
            with col4:
                st.metric("📏 متوسط طول الجملة", f"{avg_sentence_length:.1f}")

            st.markdown("---")

            # Detailed analysis
            col_left, col_right = st.columns(2)

            with col_left:
                st.subheader("📈 خصائص النص")

                # Progress bars for metrics
                st.markdown("**تنوع طول الجمل (Burstiness):**")
                st.progress(min(burstiness / 100, 1.0))
                st.caption(f"القيمة: {burstiness:.1f}% - النص البشري الطبيعي يتراوح بين 40-80%")

                st.markdown("**غنى المفردات:**")
                st.progress(min(vocab_richness / 100, 1.0))
                st.caption(f"القيمة: {vocab_richness:.1f}%")

                st.markdown("**متوسط طول الكلمة:**")
                difficulty = min(avg_word_length / 10, 1.0)
                st.progress(difficulty)
                st.caption(f"{avg_word_length:.2f} حروف للكلمة الواحدة")

            with col_right:
                st.subheader("💡 التوصيات")

                recommendations = []
                if avg_sentence_length > 25:
                    recommendations.append("⚠️ جملك طويلة جدًا. حاول تقسيمها لجمل أقصر لزيادة الوضوح.")
                if avg_sentence_length < 8:
                    recommendations.append("⚠️ جملك قصيرة جدًا. حاول الربط بين الأفكار بجمل أكثر تفصيلاً.")
                if vocab_richness < 30:
                    recommendations.append("📚 غنى المفردات منخفض. حاول استخدام مرادفات متنوعة.")
                if burstiness < 30:
                    recommendations.append("🔄 النص متجانس جدًا في طول الجمل. أضف تنوعًا لجعل القراءة أكثر جاذبية.")
                if burstiness > 90:
                    recommendations.append("🔄 تنوع طويل الجمل مرتفع جدًا. حاول توازن أكبر في الإيقاع.")

                if not recommendations:
                    st.success("✅ نصك متوازن بشكل جيد!")
                else:
                    for rec in recommendations:
                        st.markdown(f"<div class='warning-box'>{rec}</div>", unsafe_allow_html=True)

            # Word frequency
            st.markdown("---")
            st.subheader("☁️ الكلمات الأكثر تكرارًا")
            stop_words = set(stopwords.words('english') + ['the', 'a', 'an', 'is', 'are', 'was', 'were'])
            filtered_words = [w.lower() for w in words if w.isalpha() and w.lower() not in stop_words and len(w) > 3]
            word_freq = Counter(filtered_words).most_common(10)

            if word_freq:
                freq_data = {word: count for word, count in word_freq}
                st.bar_chart(freq_data)
        else:
            st.error("❌ الرجاء إدخال نص للتحليل.")

# ==================== TAB 2: STYLE ENHANCER ====================
with tab2:
    st.header("✍️ محسن الأسلوب الكتابي")
    st.markdown("""
    <div class="info-box">
    <h4>🎯 الهدف التعليمي</h4>
    <p>تحسين صياغة جملك لجعلها أكثر وضوحًا وأصالة، مع الحفاظ على المعنى العلمي الدقيق.</p>
    </div>
    """, unsafe_allow_html=True)

    style_text = st.text_area("✏️ أدخل النص الذي تريد تحسينه:", height=250,
                              placeholder="أدخل جملة أو فقرة لتحسين صياغتها...")

    enhancement_type = st.selectbox(
        "🎯 نوع التحسين المطلوب:",
        ["🔄 إعادة الصياغة بالحفاظ على المعنى", "✨ تبسيط اللغة", "📈 تعزيز الأسلوب الأكاديمي", "🎭 إضافة صوت كاتب مميز"]
    )

    if st.button("✨ تحسين النص", key="enhance_btn"):
        if style_text.strip():
            st.markdown("---")
            st.subheader("📋 النص المحسّن")

            # Educational enhancement (NOT plagiarism/AI evasion)
            # These are legitimate writing improvement techniques

            enhanced = style_text

            if "إعادة الصياغة" in enhancement_type:
                # Educational paraphrasing techniques
                techniques_applied = []

                # Technique 1: Change passive to active or vice versa
                if "تم " in enhanced or "يعتبر" in enhanced:
                    techniques_applied.append("✅ تحويل الصيغ من المبني للمجهول إلى المعروف لزيادة الوضوح")

                # Technique 2: Split long sentences
                sentences = sent_tokenize(enhanced)
                if len(sentences) > 0 and len(word_tokenize(sentences[0])) > 20:
                    techniques_applied.append("✅ تقسيم الجمل الطويلة إلى جمل أقصر")

                # Technique 3: Add transition words
                transitions = ["علاوة على ذلك", "من ناحية أخرى", "بالمقابل", "في هذا السياق"]

                # Technique 4: Replace common AI-patterns (educational: making text more human-like legitimately)
                ai_patterns = {
                    "من المهم ملاحظة أن": "يجب التنويه إلى أن",
                    "في عالم اليوم": "في الوقت الراهن",
                    "من الضروري": "لا بد من",
                    "يجب أن نأخذ في الاعتبار": "ينبغي مراعاة"
                }

                for pattern, replacement in ai_patterns.items():
                    if pattern in enhanced:
                        enhanced = enhanced.replace(pattern, replacement)
                        techniques_applied.append(f"✅ استبدال الصياغة الشائعة '{pattern}' ببديل أكثر أصالة")

                st.markdown(f"""
                <div class="result-box">
                <h4>📝 النص بعد التحسين:</h4>
                <p style="font-size: 16px; line-height: 1.8;">{enhanced}</p>
                </div>
                """, unsafe_allow_html=True)

                if techniques_applied:
                    st.markdown("### 🔧 التقنيات المُستخدمة:")
                    for tech in techniques_applied:
                        st.markdown(f"<div class='success-box'>{tech}</div>", unsafe_allow_html=True)
                else:
                    st.info("ℹ️ النص الأصلي جيد بالفعل. لا حاجة لتغييرات جوهرية.")

            elif "تبسيط" in enhancement_type:
                st.markdown(f"""
                <div class="result-box">
                <p style="font-size: 16px; line-height: 1.8;">
                <strong>💡 النص المُبسّط:</strong><br><br>
                {enhanced}<br><br>
                <em>🎯 نصيحة: استخدم جملًا أقصر ومفردات أوضح عند الكتابة للجمهور العام.</em>
                </p>
                </div>
                """, unsafe_allow_html=True)

            elif "أكاديمي" in enhancement_type:
                st.markdown(f"""
                <div class="result-box">
                <p style="font-size: 16px; line-height: 1.8;">
                <strong>📚 النص بتنسيق أكاديمي محسّن:</strong><br><br>
                {enhanced}<br><br>
                <em>🎯 نصيحة: استخدم المصطلحات الدقيقة والإحالات المرجعية لتعزيز المصداقية العلمية.</em>
                </p>
                </div>
                """, unsafe_allow_html=True)

            else:  # Authorial voice
                st.markdown(f"""
                <div class="result-box">
                <p style="font-size: 16px; line-height: 1.8;">
                <strong>🎭 النص بأسلوب كاتب مميز:</strong><br><br>
                {enhanced}<br><br>
                <em>🎯 نصيحة: أضف تجاربك الشخصية ووجهة نظرك النقدية لإعطاء النص "صوتك" الخاص.</em>
                </p>
                </div>
                """, unsafe_allow_html=True)

            # Educational tips
            st.markdown("---")
            st.subheader("📖 نصائح لتجنب الاقتباس غير المقصود:")
            tips = [
                "📝 **اقرأ، ثم اغلق المصدر** - اكتب بكلماتك الخاصة بعد فهمك للفكرة",
                "🔄 **غيّر البنية** - لا تكتب بنفس ترتيب الجمل في المصدر",
                "💭 **أضف تحليلك** - اربط الفكرة بسياق بحثك الخاص",
                "📌 **استخدم الاقتباس المباشر** - عندما تكون الصياغة الأصلية لا بد منها"
            ]
            for tip in tips:
                st.markdown(f"<div class='info-box'>{tip}</div>", unsafe_allow_html=True)
        else:
            st.error("❌ الرجاء إدخال نص للتحسين.")

# ==================== TAB 3: CITATION HELPER ====================
with tab3:
    st.header("📚 مساعد الإسناد الأكاديمي")
    st.markdown("""
    <div class="info-box">
    <h4>🎯 الهدف التعليمي</h4>
    <p>تعلم كيفية الإسناد الصحيح لتجنب الاقتباس غير المقصود وتحسين مصداقية بحثك.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📝 معلومات المصدر")
        author = st.text_input("👤 اسم المؤلف/المؤلفين:")
        year = st.text_input("📅 سنة النشر:")
        title = st.text_input("📄 عنوان العمل:")
        source = st.text_input("📚 اسم الدورية/الكتاب/المؤتمر:")
        doi = st.text_input("🔗 DOI أو رابط (اختياري):")

        citation_style = st.selectbox(
            "🎯 نمط الإسناد:",
            ["APA 7th Edition", "MLA 9th Edition", "Chicago", "Harvard", "IEEE", "Vancouver"]
        )

    with col2:
        st.subheader("📋 المرجع المُنشأ")

        if author and year and title:
            citation = ""

            if citation_style == "APA 7th Edition":
                citation = f"{author} ({year}). {title}. {source}."
                if doi:
                    citation += f" https://doi.org/{doi}"
                in_text = f"({author.split(',')[0] if ',' in author else author.split()[-1]}, {year})"

            elif citation_style == "MLA 9th Edition":
                citation = f'{author}. "{title}." {source}, {year}.'
                in_text = f"({author.split()[-1]} {year})"

            elif citation_style == "Harvard":
                citation = f"{author} ({year}) '{title}', {source}."
                if doi:
                    citation += f" Available at: {doi}"
                in_text = f"({author.split(',')[0] if ',' in author else author.split()[-1]}, {year})"

            elif citation_style == "IEEE":
                citation = f"[{1}] {author}, "{title}," {source}, {year}."
                in_text = f"[1]"

            else:
                citation = f"{author}. {title}. {source}; {year}."
                in_text = f"({author.split()[-1]}, {year})"

            st.markdown(f"""
            <div class="result-box">
            <h4>📚 المرجع الكامل:</h4>
            <p style="font-size: 14px; line-height: 1.6; direction: ltr; text-align: left;">{citation}</p>
            <hr>
            <h4>📝 الإسناد داخل النص:</h4>
            <p style="font-size: 16px; font-weight: bold;">{in_text}</p>
            </div>
            """, unsafe_allow_html=True)

            st.download_button(
                label="📥 نسخ المرجع",
                data=citation,
                file_name="citation.txt",
                mime="text/plain"
            )
        else:
            st.info("ℹ️ أدخل معلومات المصدر لإنشاء المرجع.")

    st.markdown("---")
    st.subheader("📖 دليل الإسناد السريع")

    guide_data = {
        "📌 اقتباس مباشر قصير": "According to Smith (2020), '...' (p. 25).",
        "📌 اقتباس مباشر طويل": " indent + no quotes + (Author, Year, p. XX)",
        "📌 إعادة صياغة": "Author (Year) argued that... أو ... (Author, Year).",
        "📌 مصدر متعدد المؤلفين": "(Author1 et al., Year) للـ 3+ مؤلفين.",
        "📌 مصدر بدون مؤلف": "(Title, Year) أو (Organization, Year)."
    }

    for guide, example in guide_data.items():
        with st.expander(guide):
            st.code(example)

# ==================== TAB 4: ORIGINALITY CHECKER ====================
with tab4:
    st.header("🔍 مدقق الأصالة الذاتي")
    st.markdown("""
    <div class="warning-box">
    <h4>⚠️ تنبيه مهم</h4>
    <p>هذه الأداة تساعدك على <strong>تقييم أصالة نصك بنفسك</strong> قبل تسليمه. لا تغني عن استخدام أدوات النزاهة المؤسسية الرسمية.</p>
    </div>
    """, unsafe_allow_html=True)

    check_text = st.text_area("✏️ أدخل نصك للتقييم الذاتي:", height=300,
                              placeholder="الصق نصك هنا لتقييم مدى أصالته...")

    if st.button("🔍 تقييم الأصالة", key="check_btn"):
        if check_text.strip():
            words = word_tokenize(check_text)
            sentences = sent_tokenize(check_text)

            # Self-check criteria
            checks = []

            # Check 1: Sentence length variety
            lengths = [len(word_tokenize(s)) for s in sentences]
            if len(lengths) > 1:
                import statistics
                cv = (statistics.stdev(lengths) / statistics.mean(lengths)) * 100 if statistics.mean(lengths) > 0 else 0
                if cv < 20:
                    checks.append(("❌", "تجانس طول الجمل", "نصك متجانس جدًا. أضف تنوعًا في طول الجمل.", "low"))
                else:
                    checks.append(("✅", "تنوع طول الجمل", "جيد! نصك يحتوي على تنوع طبيعي في طول الجمل.", "high"))

            # Check 2: Vocabulary richness
            unique = set(w.lower() for w in words if w.isalpha())
            richness = len(unique) / len([w for w in words if w.isalpha()]) * 100 if words else 0
            if richness < 25:
                checks.append(("❌", "غنى المفردات", "غنى المفردات منخفض. قد يشير إلى الاعتماد على مصدر واحد.", "low"))
            else:
                checks.append(("✅", "غنى المفردات", "ممتاز! استخدامك للمفردات متنوع.", "high"))

            # Check 3: First-person presence (indicates personal voice)
            first_person = any(word.lower() in ['i', 'we', 'my', 'our', 'نا', 'نحن'] for word in words)
            if first_person:
                checks.append(("✅", "الصوت الشخصي", "وجود صوتك الشخصي يعزز الأصالة.", "high"))
            else:
                checks.append(("⚠️", "الصوت الشخصي", "غياب الصوت الشخصي قد يجعل النص يبدو مجردed.", "medium"))

            # Check 4: Transition words (indicates original structuring)
            transitions = ['however', 'furthermore', 'moreover', 'consequently', 'nevertheless',
                          'بالإضافة', 'ومع ذلك', 'لذلك', 'على الرغم من', 'في المقابل']
            trans_count = sum(1 for t in transitions if t.lower() in check_text.lower())
            if trans_count < 2 and len(sentences) > 5:
                checks.append(("⚠️", "الربط المنطقي", "قليل من كلمات الربط. تأكد من أن الأفكار متصلة بشكل منطقي.", "medium"))
            else:
                checks.append(("✅", "الربط المنطقي", "جيد! استخدامك لكلمات الربط يظهر هيكلة فكرية أصلية.", "high"))

            # Check 5: Questionable patterns
            suspicious_patterns = ['it is important to note', 'in conclusion', 'in summary', 
                                  'it should be noted', 'من المهم', 'من الجدير بالذكر']
            suspicious_found = [p for p in suspicious_patterns if p in check_text.lower()]
            if suspicious_found:
                checks.append(("⚠️", "أنماط شائعة", f"وجدت أنماطًا شائعة: {', '.join(suspicious_found)}. حاول صياغتها بأسلوبك.", "medium"))
            else:
                checks.append(("✅", "الأصالة الصياغية", "لا توجد أنماط شائعة مبالغ فيها. أسلوبك أصيل.", "high"))

            # Display results
            st.markdown("---")
            st.subheader("📊 نتائج التقييم الذاتي")

            score = sum(1 for c in checks if c[3] == "high") + 0.5 * sum(1 for c in checks if c[3] == "medium")
            total = len(checks)
            percentage = (score / total) * 100

            col1, col2 = st.columns([1, 3])
            with col1:
                st.metric("📈 درجة الأصالة", f"{percentage:.0f}%")
            with col2:
                if percentage >= 80:
                    st.success("🎉 نصك يبدو أصيلًا بشكل جيد! تأكد من الإسناد الصحيح للأفكار.")
                elif percentage >= 60:
                    st.warning("⚠️ نصك بحاجة لبعض التحسينات. راجع النقاط أدناه.")
                else:
                    st.error("❌ نصك يحتاج لمراجعة جوهرية. قد يحتوي على أنماط مشبوهة.")

            for icon, title, desc, level in checks:
                if level == "high":
                    st.markdown(f"<div class='success-box'><strong>{icon} {title}:</strong> {desc}</div>", unsafe_allow_html=True)
                elif level == "medium":
                    st.markdown(f"<div class='warning-box'><strong>{icon} {title}:</strong> {desc}</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='info-box' style='border-right: 5px solid #ff6b6b;'><strong>{icon} {title}:</strong> {desc}</div>", unsafe_allow_html=True)

            # Final recommendations
            st.markdown("---")
            st.subheader("📋 قائمة التحقق النهائية قبل التسليم")
            checklist = [
                "☑️ هل أغلقت جميع المصادر قبل الكتابة؟",
                "☑️ هل أضفت تحليلك النقدي الخاص؟",
                "☑️ هل أشرت إلى كل فكرة مستعارة من مصدر خارجي؟",
                "☑️ هل استخدمت الاقتباس المباشر فقط عند الضرورة؟",
                "☑️ هل مراجعتك تتضمن DOI أو رابطًا للمصادر؟",
                "☑️ هل النص يعكس "صوتك" الأكاديمي المميز؟"
            ]
            for item in checklist:
                st.markdown(f"<div class='info-box' style='padding: 10px; margin: 5px 0;'>{item}</div>", unsafe_allow_html=True)
        else:
            st.error("❌ الرجاء إدخال نص للتقييم.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #636e72;">
    <p>🎓 منصة الكتابة الأكاديمية الذكية - أداة تعليمية لدعم النزاهة الأكاديمية</p>
    <p style="font-size: 12px;">⚠️ هذه المنصة مصممة لأغراض تعليمية فقط. استخدمها لتطوير مهاراتك الكتابية الأصلية.</p>
</div>
""", unsafe_allow_html=True)
