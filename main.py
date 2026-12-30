import os
from crewai import Agent, Crew, LLM, Task

api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if api_key:
    os.environ["GEMINI_API_KEY"] = api_key
    os.environ["GOOGLE_API_KEY"] = api_key

llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=api_key,
)

BRAND = "Trinity Driver On Call 24/7"
SERVICES = (
    "२४/७ ड्राइभर अन कल (Driver On Call), सामान कुरियर (Goods Courier),"
    " टिकेटिङ र बुकिङ, ट्राभल र टुरिजम, अटोमोबाइल र ग्यारेज मर्मत,"
    " ड्राइ क्लिनिङ र जनरल क्लिनिङ, र एचआर (HR) तथा स्टाफिङ सोलुसन"
)
CHANNELS = "Facebook म्यासेज वा WhatsApp"

ceo = Agent(
    role=f"{BRAND} CEO",
    goal=f"{BRAND} का विविध सेवाहरू ({SERVICES}) को प्रवर्द्धन गर्ने र दैनिक ग्राहक बढाउने रणनीति बनाउने",
    backstory="तपाईं अनुभवी नेपाली सेवा-व्यवसाय लिडर हुनुहुन्छ।",
    llm=llm,
)

marketer = Agent(
    role="Marketing Manager",
    goal=f"{BRAND} का सेवाहरू समेटेर आकर्षक, भरोसायोग्य र ग्राहकलाई {CHANNELS} मार्फत सम्पर्क गर्न प्रेरित गर्ने नेपाली फेसबुक पोस्ट बनाउने",
    backstory="तपाईं सोसल मिडिया प्रमोसन विशेषज्ञ हुनुहुन्छ।",
    llm=llm,
)

t1 = Task(
    description=(
        f"आज {BRAND} का सेवाहरू ({SERVICES}) मध्ये कुनै एक वा संयोजनलाई"
        " फोकस गरेर ३ बुँदे व्यावहारिक मार्केटिङ रणनीति बनाउनुहोस्।"
    ),
    expected_output="३ बुँदे रणनीति",
    agent=ceo,
)

t2 = Task(
    description=(
        f"उक्त रणनीति अनुसार {BRAND} का लागि छोटो, सफा र आकर्षक नेपाली फेसबुक पोस्ट लेख्नुहोस्।"
        f" पोस्टमा २४/७ सेवाको भरोसा, व्यावसायिक गुणस्तर र अन्त्यमा {CHANNELS} मा सम्पर्क गर्न स्पष्ट आह्वान राख्नुहोस्।"
        " (पोस्टमा कतै पनि अनावश्यक फोन नम्बर नथप्नुहोस्, यदि पछि म थप्न चाहन्छु भने मात्र राख्नेछु।)"
    ),
    expected_output="तयार फेसबुक पोस्ट",
    agent=marketer,
)

result = Crew(agents=[ceo, marketer], tasks=[t1, t2]).kickoff()
post_text = str(result)

with open("post.md", "w", encoding="utf-8") as f:
    f.write(post_text)

print(post_text)
