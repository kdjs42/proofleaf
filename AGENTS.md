# Proofleaf 排版约定

## 工作流程

1. 使用完整 TeX Live、XeLaTeX 和 UTF-8。复制 main.tex 与 proofleaf.tex 起稿，短作业参考 examples/basics/short.tex。proofleaf.tex 已包含文档类。不要重复加载文档类或自行替换字体。样章入口 examples/math/showcase.tex 依赖六章源文件，来源与许可见同目录 SOURCE.md。代码、算法及跨页推导示例见 examples/dsp，可在目录内检索命令用例。
2. 保持黑白、紧凑、宋体正文。主标题居中，章与节标题左对齐。默认启用独立居中封面，副标题、署名和日期按需填写。长文用 \ShowContents 单独排目录。短报告需要标题和正文同页时使用 \HideCover 并省略目录。关闭封面但保留目录时，正文从第一章开始，整篇不另印主标题。默认按章换页。用 \SetChapterBreak{continuous} 切换为章间接排，\SetChapterBreak{page} 恢复默认。节和小节始终接排，页尾空间不足时让标题与开头内容一起换页。按节拆分文件时使用 \input，避免 \include 或手动强制分页。页眉左为章名，右为本页第一个实际出现的节名，未出现时沿用当前节。两章同页时左侧章名与右侧首节对应。页脚居中页码。
3. 使用模板命令，避免手填编号。完成后运行 python3 build.py 文档.tex。启用文献时追加 --bib。修复报错、缺字、越界和未解析引用。逐页查看 PDF，核对目录、页眉、页码、换行、图表和跨页位置。日志检查不能替代目视检查。交付 PDF 和可独立重编译的全部源文件。无法编译或检查时说明具体限制。

## 内容与公式

- 用 \Chapter、\Topic、\Subtopic。\definitionblock、\theoremblock、\problem、\exerciseblock 接受可选方括号标题和必填正文。保留粗宋类别、编号、灰底与左边线。无标题时省去方括号。证明和解答用 \lab，提示用 \hint。
- 双线体统一使用标准 \mathbb。大写 A 至 Z 自动采用 AMS Blackboard Bold，小写和数字保留 Latin Modern Math。无需单独定义期望符号。见 examples/basics/blackboard.tex。
- 自然指数使用 \expE{...}，沿用 G。普通幂保持原样。\SumM 专用于指定上下限，其他求和按实际符号检查视觉间距。短并列式优先用逗号和 \enspace。
- 独立展示公式默认全部编号。无文字隔开的连续推导共用编号。用 equation 包裹 Derivation，等号对齐，编号在右侧整组垂直居中。长式按结构换行，续行写 &\ContinueTerm{}+，加号与右侧首项对齐，无额外缩进。禁止为塞入行宽整体缩小公式。
- 长推导允许在同一 align 内跨页。参考 examples/dsp/energy.tex 中 EnergyCross。中间行用 \notag，合适断点用 \displaybreak[0]，不可拆处用双反斜杠加星号。续页直接从等号继续，保持同一列，不重复左端，不加提示。末段可局部使用 aligned，让唯一编号在末段居中。版面变化后重新检查，若恢复同页则整组居中。
- 内容框可跨页，续页保持灰底和左边线，不重复标题、类别、编号或续标。短框可局部用 \KeepStatementtrue。防止标题孤悬，必要时在标题前用 \ReserveSpace。保持行距稳定。
- 图题在下，表题在上，优先三线表。用 \FigRef、\TabRef、\EqRef 自动处理引用间距，正文引用不加括号。

## 列表、算法和代码

- StepsList、PointsList、Subquestions 分别用于步骤、要点和独立小问。编号居中，悬挂缩进。\SetEnumStyle{层级}{样式} 支持 1 至 4 级及 decimal、paren、alpha、Alpha、roman、Roman。默认依次为 1.、(1)、(a)、(i)。\SetQuestionStyle 和 \SetBullet 独立设置。用局部分组限制作用域。
- Pseudo 配合 Inputs、Outputs、Steps。英文关键字，缩进表示范围，源码写全结束命令。行号居中。\Comment{中文说明} 自动添加行尾井号。用 \AlgorithmRef、\LineLabel、\LineRef。
- CodeBlock 用于长代码，CodeSnippet 用于短片段，内部用 lstlisting 或 lstinputlisting 并指定语言。Fira Mono，关键字加粗，注释淡化，遵循原语言语法。行内 \code 无底色。

## 可选功能

用 \ShowCover 恢复封面。参考文献与脚注仍待完善。需要时在模板后载入 literature.tex，登记真实 .bib，使用 \Source 和 \PrintSources。文献上标方括号，脚注裸数字，两者均放在对应中文标点之前。网址与 DOI 接排自然换行。未启用文献模块但使用脚注时也遵守标点位置。
