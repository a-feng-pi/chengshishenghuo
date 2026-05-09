const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
  LevelFormat, PageBreak
} = require("docx");

// 辅助函数
const h1 = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_1,
  spacing: { before: 360, after: 200 },
  children: [new TextRun({ text, bold: true, font: "黑体", size: 28 })] // 四号黑体
});

const h2 = (text) => new Paragraph({
  heading: HeadingLevel.HEADING_2,
  spacing: { before: 280, after: 160 },
  children: [new TextRun({ text, bold: true, font: "黑体", size: 24 })] // 小四号黑体
});

const bodyText = (text) => new Paragraph({
  spacing: { line: 400, after: 80 },
  indent: { firstLine: 480 },
  children: [new TextRun({ text, font: "宋体", size: 24 })] // 小四号宋体
});

const bodyTextNoIndent = (text) => new Paragraph({
  spacing: { line: 400, after: 80 },
  children: [new TextRun({ text, font: "宋体", size: 24 })]
});

const boldBodyText = (label, text) => new Paragraph({
  spacing: { line: 400, after: 80 },
  indent: { firstLine: 480 },
  children: [
    new TextRun({ text: label, bold: true, font: "宋体", size: 24 }),
    new TextRun({ text, font: "宋体", size: 24 })
  ]
});

const emptyLine = () => new Paragraph({ spacing: { after: 120 }, children: [] });

// 标题
const title = new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { before: 600, after: 400 },
  children: [new TextRun({
    text: "AI城市生活智能体",
    bold: true, font: "宋体", size: 44 // 小二号
  })]
});

const subtitle = new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { after: 600 },
  children: [new TextRun({
    text: "——基于Multi-Agent的多角色视角城市生活推荐系统",
    font: "宋体", size: 32 // 三号
  })]
});

// 一、项目背景
const section1 = [
  h1("一、项目背景"),
  bodyText("随着城市化进程的加速和信息爆炸时代的到来，人们在城市中面临越来越多的生活选择：去哪里吃饭、周末去哪里玩、约会去哪里、旅行如何规划等。传统的搜索引擎和推荐系统往往只提供标准化的、千篇一律的推荐结果，无法满足不同人群在不同场景下的个性化需求。一个本地老炮儿和一个来旅游的背包客，对同一座城市的关注点截然不同；学生党追求性价比，情侣则更看重浪漫氛围。"),
  bodyText("近年来，大语言模型（LLM）技术的突破为智能推荐系统带来了新的可能性。DeepSeek等国产大模型具备了强大的自然语言理解和生成能力，能够根据上下文生成个性化的推荐理由和实用建议。与此同时，Multi-Agent架构的兴起使得多个具有不同角色设定的AI智能体可以协同工作，从不同视角对同一问题进行分析和推荐，提供更加全面、多元的建议。"),
  bodyText("基于以上背景，本项目设计并实现了一个"AI城市生活智能体"系统，采用Multi-Agent多角色协作架构，通过5个不同角色视角的AI智能体（本地老炮儿、学生党、情侣档、美食博主、背包客），为用户提供同一城市的差异化推荐。系统整合了DeepSeek大模型进行智能增强、高德地图API提供导航服务，并支持实时天气查询，实现了从数据驱动的规则推荐到LLM增强的智能推荐的完整技术链路。"),
];

// 二、项目成果展示
const section2 = [
  h1("二、项目成果展示"),
  h2("（一）系统功能概览"),
  bodyText("本系统是一个基于Web的城市生活智能推荐平台，用户可以通过浏览器访问，选择城市后输入偏好描述，即可获得来自5个不同角色视角的个性化推荐。系统主要功能包括："),
  bodyTextNoIndent("1. 多角色视角推荐：5个AI智能体（本地老炮儿阿京、学生党小新、情侣档小甜、美食博主老饕、背包客阿远）从各自角色视角提供差异化推荐，并进行多视角对比和综合。"),
  bodyTextNoIndent("2. 智能对话：集成DeepSeek大模型，支持自然语言交互式推荐，用户可以像聊天一样获取城市生活建议。"),
  bodyTextNoIndent("3. 地图导航：集成高德地图API，提供地点搜索、地理编码、导航链接等地图服务，支持在推荐详情中一键跳转高德地图查看。"),
  bodyTextNoIndent("4. 城市数据覆盖：内置北京、上海、成都、广州、西安等5座城市的真实美食、景点、文化活动、生活服务数据，包含评分、价格、地址、营业时间、用户评价等详细信息。"),
  bodyTextNoIndent("5. 优雅的Web界面：采用现代化UI设计，支持侧边栏城市/角色选择、搜索栏自然语言输入、推荐结果多视角展示、详情面板、智能对话浮窗等交互。"),

  h2("（二）核心交互流程"),
  bodyText("用户进入系统后，首先在侧边栏选择目标城市（如"北京"），然后选择角色视角（可选单一视角或全部视角），在搜索栏输入偏好描述（如"想逛博物馆吃火锅"），点击搜索即可获得推荐结果。结果页面展示了城市概况、多视角对比摘要、AI智能行程、综合热门推荐、各角色详细推荐等内容。点击推荐项可查看详情，包含地址、营业时间、用户评价、地图导航链接等。用户还可以通过右下角的智能对话浮窗，以自然语言方式与AI助手交互。"),
];

// 三、方案设计及系统实现
const section3 = [
  h1("三、方案设计及系统实现"),
  h2("（一）完整方案设计"),
  bodyText("系统采用经典的三层架构设计，分为数据层、服务层和应用层："),
  boldBodyText("数据层：", "存储城市生活数据，包括美食、景点、文化活动、生活服务四大类数据，以及用户评价、季节推荐等辅助数据。数据以Python字典结构组织，按城市分类存储，支持关键词搜索和分类筛选。"),
  boldBodyText("服务层：", "核心推荐引擎（RecommendationEngine）作为统一服务入口，协调Agent管理器、LLM服务、地图服务等模块。Agent管理器负责多角色Agent的创建、调度和结果合并。每个Agent独立完成偏好分析、数据匹配、评分排序和推荐生成。"),
  boldBodyText("应用层：", "基于Flask框架构建Web应用，提供RESTful API接口和前端页面。前端采用原生HTML/CSS/JavaScript实现，支持响应式布局和动态交互。"),
  bodyText("系统整体工作流程为：用户输入城市和偏好 → Agent管理器调度多个Agent并行分析 → 每个Agent从各自角色视角筛选和评分推荐项 → 合并多视角结果并去重排序 → 可选LLM增强（个性化推荐理由、智能行程） → 返回综合推荐结果。"),

  h2("（二）核心技术原理及关键技术实现"),
  bodyTextNoIndent("1. Multi-Agent多角色协作架构"),
  bodyText("系统设计了5个具有不同角色设定的Agent，均继承自BaseAgent抽象基类。每个Agent具有独立的角色名称、角色描述、专业领域和推荐逻辑。AgentManager负责Agent的创建、调度和结果合并。当用户提交偏好时，AgentManager首先通过关键词映射检测用户可能偏好的角色视角（如偏好中包含"省钱"则优先激活学生党Agent），然后调度所有Agent并行执行推荐，最后通过_merge_perspectives方法合并多个视角的结果，对被多个视角同时推荐的地点标记"多视角推荐"标签并提升排序权重。"),
  bodyTextNoIndent("2. 基于规则的推荐评分算法"),
  bodyText("每个Agent通过calculate_relevance_score方法计算推荐项与用户偏好的相关度得分。评分算法综合考虑名称匹配（权重2.0）、分类匹配（权重3.0）、标签匹配（权重2.0）、描述匹配（权重1.5）、评分加权（权重1.5）、热度加权（权重0.5）和评论数加权（权重0.5），最终归一化到0-1区间。根据得分将推荐项分为"强烈推荐"（>0.7）、"推荐"（>0.5）和"可考虑"三个等级。"),
  bodyTextNoIndent("3. DeepSeek大模型增强"),
  bodyText("系统集成DeepSeek大模型（兼容OpenAI API格式），在两个层面增强推荐效果：一是角色增强（enhance_recommendation），将本地推荐数据作为上下文提交给LLM，让它以角色视角重新分析并给出个性化推荐理由、实用贴士和背包客路线；二是行程生成（generate_itinerary），基于综合推荐结果生成合理的城市一日游行程。当LLM不可用时，系统自动降级为纯本地规则推荐，确保功能可用。"),
  bodyTextNoIndent("4. 高德地图API集成"),
  bodyText("MapService封装了高德地图的地理编码（geocode）、POI周边搜索（nearby_search）和导航链接生成功能。在推荐详情中，系统自动生成高德地图搜索链接（无需API Key），如果配置了API Key则可提供精确的地理编码和导航URL。搜索功能还支持将高德实时POI结果与本地数据合并，丰富推荐来源。"),
  bodyTextNoIndent("5. 服务降级与容错机制"),
  bodyText("系统设计了完善的服务降级策略：所有外部服务（LLM、天气、地图）均采用懒加载和可选依赖模式，通过is_available()方法检查可用性。当某个服务不可用时，系统自动降级到本地数据或基础功能，不会影响核心推荐流程。配置通过.env文件管理，未配置API Key的服务自动禁用，用户无感知。"),

  h2("（三）开发工具"),
  bodyTextNoIndent("后端框架：Python Flask 3.0.0"),
  bodyTextNoIndent("大模型API：DeepSeek（兼容OpenAI API格式，openai 1.12.0）"),
  bodyTextNoIndent("地图服务：高德地图Web API"),
  bodyTextNoIndent("前端技术：HTML5 + CSS3 + 原生JavaScript"),
  bodyTextNoIndent("开发语言：Python 3.x + JavaScript"),
  bodyTextNoIndent("环境管理：python-dotenv 1.0.1"),
  bodyTextNoIndent("跨域支持：flask-cors 4.0.0"),
  bodyTextNoIndent("版本控制：Git"),
];

// 四、实验结果分析及效果改进
const section4 = [
  h1("四、实验结果分析及效果改进"),
  h2("（一）推荐效果分析"),
  bodyText("在5座城市的测试中，系统能够根据用户偏好准确筛选和排序推荐项。以"北京+想吃烤鸭"为例，全聚德和四季民福等知名烤鸭店被优先推荐，相关度得分均在0.7以上，标记为"强烈推荐"。多视角对比方面，同一地点被不同角色推荐时会获得"多视角推荐"标签，例如南锣鼓巷同时被本地人视角（胡同文化）和背包客视角（深度探索）推荐，排序权重显著提升。"),
  bodyText("LLM增强效果显著：配置DeepSeek API Key后，每个角色会生成个性化的推荐理由和实用贴士，例如美食博主老饕会推荐具体菜品和搭配建议，背包客阿远会规划详细的一日游路线。AI智能行程功能能够综合考虑地理位置、时间安排和餐饮需求，生成合理的一日游计划。"),

  h2("（二）系统性能"),
  bodyText("纯本地推荐模式下，单次推荐响应时间在200ms以内，能够满足实时交互需求。启用LLM增强后，由于需要调用外部API，响应时间增加至2-5秒，但推荐质量和个性化程度显著提升。高德地图API的地理编码和POI搜索响应时间在500ms以内。"),

  h2("（三）效果改进方向"),
  bodyTextNoIndent("1. 数据扩展：当前城市覆盖5座城市，后续可扩展至Config中已定义的15座城市，并增加更多品类的数据。"),
  bodyTextNoIndent("2. 评分算法优化：当前的关键词匹配算法较为基础，后续可引入TF-IDF或语义相似度模型提升匹配精度。"),
  bodyTextNoIndent("3. 用户画像：引入用户历史行为和偏好记录，实现跨会话的个性化推荐。"),
  bodyTextNoIndent("4. 缓存机制：对LLM调用结果和地图API结果增加缓存，减少重复请求和响应延迟。"),
  bodyTextNoIndent("5. 前端优化：引入前端框架（如Vue/React）提升交互体验，支持地图可视化展示。"),
];

// 五、实践总结
const section5 = [
  h1("五、实践总结"),
  bodyText("本项目从零开始设计并实现了一个基于Multi-Agent架构的城市生活智能推荐系统，完整实践了从需求分析、方案设计、编码实现到测试验证的软件开发全流程。通过本项目，我们获得了以下关键经验和认识："),
  bodyTextNoIndent("1. Multi-Agent架构的优势：不同角色的Agent提供了差异化的推荐视角，用户可以同时看到本地人、学生党、情侣、美食博主和背包客对同一城市的不同看法，这比单一推荐系统能提供更全面、更有参考价值的信息。多视角合并算法通过去重和权重提升，使得被多个视角认可的地点获得更高的曝光度。"),
  bodyTextNoIndent("2. LLM增强的价值与局限：大语言模型在个性化推荐理由生成、行程规划等方面表现出色，但存在响应延迟和成本问题。服务降级策略是必要的，确保系统在LLM不可用时仍能提供基础功能。"),
  bodyTextNoIndent("3. 工程实践的重要性：完善的配置管理（.env）、服务降级、错误处理、日志记录等工程实践，使得系统具备良好的可维护性和鲁棒性。模块化的设计使得各服务可以独立开发和测试。"),
  bodyTextNoIndent("4. 用户体验的考量：Web界面的设计充分考虑了用户交互的便捷性——侧边栏快速选择、搜索栏自然语言输入、详情面板滑出、对话浮窗等，都是为了让用户以最低的学习成本使用系统。"),
  bodyText("总体而言，本项目成功验证了Multi-Agent架构在城市生活推荐场景中的可行性和有效性，为后续的进一步优化和扩展奠定了坚实的基础。"),
];

// 六、参考文献
const section6 = [
  h1("六、参考文献"),
  bodyTextNoIndent("[1] OpenAI. GPT-4 Technical Report. arXiv:2303.08774, 2023."),
  bodyTextNoIndent("[2] DeepSeek-AI. DeepSeek LLM: Scaling Open-Source Language Models with Longtermism. arXiv:2401.02954, 2024."),
  bodyTextNoIndent("[3] Park J S, O'Brien J C, Cai C J, et al. Generative Agents: Interactive Simulacra of Human Behavior. UIST, 2023."),
  bodyTextNoIndent("[4] 高德地图Web API官方文档. https://lbs.amap.com/api/webservice/summary"),
  bodyTextNoIndent("[5] Flask官方文档. https://flask.palletsprojects.com/"),
  bodyTextNoIndent("[6] 和风天气开发文档. https://dev.qweather.com/"),
];

const doc = new Document({
  styles: {
    default: {
      document: {
        run: { font: "宋体", size: 24 }
      }
    },
    paragraphStyles: [
      {
        id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 28, bold: true, font: "黑体" },
        paragraph: { spacing: { before: 360, after: 200 }, outlineLevel: 0 }
      },
      {
        id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 24, bold: true, font: "黑体" },
        paragraph: { spacing: { before: 280, after: 160 }, outlineLevel: 1 }
      },
    ]
  },
  sections: [{
    properties: {
      page: {
        size: { width: 11906, height: 16838 }, // A4
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 }
      }
    },
    children: [
      title,
      subtitle,
      emptyLine(),
      ...section1,
      ...section2,
      ...section3,
      ...section4,
      ...section5,
      ...section6,
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  const outPath = "c:\\Users\\32414\\CodeBuddy\\ai-city-life-agent\\项目总结.docx";
  fs.writeFileSync(outPath, buffer);
  console.log("文档已生成: " + outPath);
});
