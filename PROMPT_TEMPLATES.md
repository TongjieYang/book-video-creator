# Prompt模板库

## 【书籍解读文案模板】

### 模板1：深度解读型
```
【输入参数】
- 书名：{book_title}
- 作者：{author}
- 核心观点数量：3个
- 目标时长：3分钟

【Prompt】
请为《{book_title}》生成一篇3分钟（约500字）的短视频口播文案，作者是{author}。

文案结构要求：
1. 开场钩子（0-20秒，约80字）：用痛点提问、金句或反常识观点抓住观众
2. 3个核心观点（20-140秒，每个约100字）：每个观点包含核心论点+具体案例
3. 金句升华（140-160秒，约50字）：提炼书中最精华的一句话
4. 行动建议（160-180秒，约70字）：说明适合人群、给出阅读建议、引导互动

语言风格：口语化、有画面感、适合口播，避免书面语。
适合平台：抖音/小红书竖屏短视频。

输出格式：
---
【开场】
{钩子内容}

【观点1】
{观点标题}
{具体阐述}

【观点2】
{观点标题}
{具体阐述}

【观点3】
{观点标题}
{具体阐述}

【金句】
{升华金句}

【行动】
{行动建议}
---
```

---

### 模板2：书单推荐型
```
【Prompt】
请为"{主题}"书单生成推荐文案，共{number}本书。

每本书的推荐格式：
- 书名：《{title}》
- 推荐理由：用1-2句话说出为什么值得读
- 适合人群：什么人必读这本书

整体结构：
1. 开场：为什么这个主题重要
2. 书单列表：逐本推荐
3. 结尾：呼吁行动

语言风格：亲切、有说服力、让人有购买/阅读欲望。
```

---

### 模板3：金句解读型
```
【Prompt】
围绕这句金句展开解读："{quote}"

要求：
1. 解释金句的字面意思
2. 结合现实生活场景举例
3. 给出具体的行动建议
4. 时长60秒，约150字

风格：温暖、治愈、有哲理
```

---

## 【分镜画面Prompt模板】

### 读书场景专用Prompt（基础版）
```
【中文】
温馨的阅读角落，木质书架上摆满了书籍，柔和的暖光从窗户洒进来，桌面上有一杯热气腾腾的咖啡，一本打开的书，复古胶片质感，电影级调色，高清细节，竖屏构图

【英文】
cozy reading nook, wooden bookshelf filled with books, soft warm light from window, steaming coffee on table, open book, vintage film texture, cinematic color grading, high detail, vertical composition, 9:16

【参数】
风格：电影感 / 文艺风
光线：暖色调 / 自然光
主体：书 / 阅读场景 / 手部特写
视角：中景 / 特写 / 俯拍
```

---

### 分镜类型库

| 分镜类型 | 场景描述 | Prompt关键词 |
|---------|---------|-------------|
| **开场封面** | 书籍3D展示 | 3d book render, floating book, dramatic lighting, particles, depth of field |
| **作者介绍** | 作者照片+年代感 | author portrait, vintage photo, biographical, nostalgic |
| **核心概念** | 抽象概念可视化 | abstract visualization, data art, symbolic imagery, thought-provoking |
| **案例场景** | 故事画面重现 | cinematic scene, movie still, dramatic composition, storytelling |
| **金句时刻** | 文字+唯美背景 | typography art, calligraphy, dreamy background, inspirational quote |
| **结尾引导** | 温馨总结场景 | warm ending, call to action, clean composition, brand identity |

---

### 通用画面Prompt模板
```
【中文模板】
{主体描述}，{场景布置}，{光线效果}，{构图方式}，{艺术风格}，竖屏9:16

【英文模板】
{subject description}, {scene arrangement}, {lighting effect}, {composition}, {art style}, vertical, 9:16, high quality, 8k

【示例】
一本摊开的古老书籍，书页在微风中轻轻翻动，周围漂浮着发光的文字和概念，温暖的金色光芒，中心构图，超现实主义风格，竖屏9:16

An ancient open book with pages gently flipping in the breeze, glowing words and concepts floating around, warm golden lighting, centered composition, surrealism style, vertical, 9:16
```

---

## 【数字人出镜Prompt模板】

### 真人讲解风格
```
【数字人外观】
年轻知性女性，28岁左右，温柔微笑，自然妆容，黑色中长发，简约白色衬衫

【场景布置】
专业书房背景，浅色调，书籍作为背景装饰，柔和的环形补光

【动作要求】
- 手部自然动作，辅助表达
- 眼神与镜头交流
- 口型同步，表情自然
- 适当的头部转动

【技术参数】
- 分辨率：1080x1920
- 帧率：30fps
- 背景虚化：f/1.8效果
- 光线：三点布光法

【Prompt】
Professional female presenter in her late 20s, gentle smile, natural makeup, black medium hair, simple white blouse. Standing in modern study room, soft ring light, bookshelf in background with shallow depth of field. Natural hand gestures, eye contact with camera, warm and trustworthy expression. Cinematic lighting, vertical portrait, 9:16, photorealistic, 8k.
```

---

### 知识付费风格（进阶）
```
【Prompt】
Elegant female intellectual, 30s, wearing glasses, blazer and turtleneck. Standing by whiteboard with book concepts mind map. Studio lighting, clean minimalist background. Confident professional posture, explaining complex ideas with clarity. Broadcast quality, sharp focus, warm skin tones. Vertical composition for social media.
```

---

## 【小红书/抖音标题生成模板】

### 爆款标题公式库（30+个模板）

#### 🔥 痛点型 (1-5)
1. 「读了{书名}才发现，我之前{错误认知}」
2. 「如果你{痛点}，一定要读这本书！」
3. 「为什么{聪明人}都在读《{书名}》？」
4. 「别再{错误做法}了，这本书告诉你答案」
5. 「{某种人群}必看！这本书改变了我的{life aspect}」

#### 🎯 数字型 (6-10)
6. 「{number}句话让你读懂《{书名}》」
7. 「这本书帮我赚了{number}万｜真实分享」
8. 「{number}分钟读完{number}万字神作」
9. 「豆瓣{number}.{number}分！今年最好的书」
10. 「{number}个颠覆认知的观点，来自《{书名}》」

#### 💥 反常识型 (11-15)
11. 「你以为{常识}，其实{真相}｜《{书名}》」
12. 「这本书被骂了{number}年，但我劝你一定要读」
13. 「《{书名}》最骗人的一句话，今天揭穿」
14. 「别读《{书名}》了，除非你接受{事实}」
15. 「大家都推荐{book}，但我觉得这本更好」

#### 🌟 金句型 (16-20)
16. 「"{quote}"｜这句话我读了{number}遍」
17. 「被《{书名}》的这句话狠狠戳中」
18. 「如果{quote}，那一定要读这本书」
19. 「记住这句话，胜过读{number}本书」
20. 「《{书名}》最惊艳的{number}句话」

#### 📚 书单型 (21-25)
21. 「{number}月书单｜这{number}本读到停不下来」
22. 「{主题}主题｜推荐{number}本神书」
23. 「豆瓣榜单｜2024年必读书单Top{number}」
24. 「熬夜读完的{number}本好书，吐血推荐」
25. 「{number}本让你{提升方向}的书｜收藏级」

#### 💡 实用型 (26-30)
26. 「如何用{方法}阅读《{书名}》？」
27. 「读《{书名}》前，你需要知道这{number}点」
28. 「{number}个技巧，让你读书效率翻倍」
29. 「这本书怎么读才不白读？」
30. 「{number}天读完《{书名}》｜我的阅读计划」

#### 🔥 进阶公式 (31+)
31. 「身份 + 痛点 + 解决方案」
   - 例：「职场人必看！30岁前读完这本书少走5年弯路」
32. 「时间限制 + 稀缺感 + 结果承诺」
   - 例：「只剩7天！这本书帮你彻底改变思维」
33. 「名人背书 + 个人体验 + 具体效果」
   - 例：「比尔盖茨推荐！这本书让我的收入翻了3倍」

---

### 话题标签库

#### 通用标签
`#读书` `#书单` `#好书推荐` `#读书分享` `#阅读`

#### 平台专属
**小红书：**
`#小红书深度读书计划` `#我的私人书单` `#书荒焦虑求推荐`
`#读书博主` `#读书成长`

**抖音：**
`#抖音好书` `#读书变现` `#知识分享` `#每日书单`

#### 内容分类
`#心理学书籍` `#商业思维` `#个人成长` `#理财书籍`
`#文学经典` `#科幻小说` `#历史书单` `#教育书籍`

#### 流量标签
`#爆款` `#干货分享` `#认知觉醒` `#自我提升`
`#女生必看` `#男生必看` `#学生党` `#上班族`

---

## 【视频描述模板】

### 小红书格式
```
📚 书名：《{title}》
👤 作者：{author}
⭐ 评分：{rating}

{一句话总结}

💡 核心收获：
• {收获1}
• {收获2}
• {收获3}

🎯 适合人群：{适合人群描述}

👇 评论区说说你读过这本书吗？
❤️ 关注我，每天一本好书

{话题标签}
```

---

### 抖音格式
```
这本书真的改变了我的{某方面}！

如果你也{痛点}，一定要看看👇

《{title}》，{一句话推荐理由}

{口播文案精简版}

#读书 #好书推荐 #{相关标签}
```
