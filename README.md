# Proofleaf

A monochrome XeLaTeX template for Chinese mathematics and computer science notes.

面向中文数学讲义、课程笔记和习题解答的 XeLaTeX 模板。采用 A4 黑白单栏、宋体正文、分级标题和可跨页的内容框，适合屏幕阅读与打印。

[数学讲义预览](examples/math/showcase.pdf) · [算法与代码预览](examples/dsp/showcase.pdf) · [排版约定](AGENTS.md)

## 在 Codex 中调用

仓库根目录包含 `SKILL.md`。在 macOS 或 Linux 上，将项目安装到当前用户的技能目录即可跨项目使用。

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/kdjs42/proofleaf.git ~/.agents/skills/proofleaf
```

新建对话，输入「请用 $proofleaf 排版这份讲义，交付 PDF 和源文件」。安装后可离线读取模板，编译仍需下列依赖。请将自己的文档保存在安装目录之外。使用上述方式安装后，可运行 `git -C ~/.agents/skills/proofleaf pull --ff-only` 更新。

## 开始使用

安装完整 TeX Live。将 `main.tex` 和 `proofleaf.tex` 放在同一目录，编辑标题与正文。模板已包含文档类。使用 Python 3 运行

```sh
python3 build.py main.tex
```

也可以在源文件所在目录连续运行三次 XeLaTeX。脚本会检查未解析引用、缺字和越界警告。输出后请检查分页、标题位置和公式断行。

## 封面与目录

默认使用居中封面，目录由 `\ShowContents` 单独开启。示例 `main.tex` 已开启目录。请在 `\begin{document}` 前设置这些选项。

| 选项 | 页面顺序 |
|---|---|
| 不加选项 | 封面 → 正文 |
| `\ShowContents` | 封面 → 目录 → 正文 |
| `\HideCover` | 主标题与正文同页 |
| `\HideCover` 和 `\ShowContents` | 目录 → 正文，省略可见主标题 |

`\ShowCover` 可以重新开启封面。副标题、署名和日期均可省略。封面不印页码，目录使用小写罗马数字，正文从第 1 页开始。主标题始终保留在 PDF 文档属性中。

## 正文分页

默认从第二章起，每章另起一页。在导言区选择一种模式即可。也可以在正文中、下一条 `\Chapter` 前切换，直到再次设置。

| 选项 | 后续各章 |
|---|---|
| `\SetChapterBreak{page}` | 另起一页（默认） |
| `\SetChapterBreak{continuous}` | 在当前页接排 |

两种模式都只控制章与章之间的分页。节和小节始终接排。页尾容不下标题和开头内容时，标题随正文自然移到下一页。拆分源文件请用 `\input`，避免 `\include` 自带的强制分页。

两章同页时，页眉右侧显示本页首个节标题，左侧显示该节所属的章。整页没有新节时沿用当前节。新章进入正文但尚无节标题时，右侧留空。

## 示例与维护

| 入口 | 内容 |
|---|---|
| [数学讲义](examples/math/showcase.tex) | 生成函数、定理、证明、图表和目录 |
| [信号处理](examples/dsp/showcase.tex) | 跨页推导、伪代码、Python 和交叉引用 |
| [短作业](examples/basics/short.tex) | 单页题解 |
| [双线体](examples/basics/blackboard.tex) | AMS 大写字母及其他字符的回退字体 |

从仓库根目录执行 `python3 build.py examples/math/showcase.tex` 即可重建数学样章。其他示例同理。所有示例共用根目录模板。修改模板后请重编四个示例，核对目录、跨页公式和链接。

独立封面和参考文献样式仍在完善。需要书目时可在模板后载入 `literature.tex`，添加书目数据库，并给编译脚本传入 `--bib`。这需要 Biber。

## 授权范围

Proofleaf 的核心模板、编译脚本、排版规范及原创示例采用 [MIT 许可证](LICENSE)，版权归 kdjs42 所有。允许商用、修改和再分发。复制或分发模板的全部或实质性部分时，请保留版权及许可声明。

使用模板排版的原创文档可以自行选择许可。普通成品 PDF 无须注明 Proofleaf，也无须公开源文件。文档中引用的第三方材料仍须遵守各自的许可。

### 单独授权的材料

- `examples/math/` 下的《生成函数与组合计数》改编自 Peter Shor 的 MIT OpenCourseWare 讲义。该样章的 PDF 和正文源文件采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，须遵守署名、非商业性使用和相同方式共享条款。详见[来源与改编说明](examples/math/SOURCE.md)。模板可独立于该样章使用。
- 第三方字体遵循各自的许可。
