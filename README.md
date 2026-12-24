# 像素街机科普 · Arcade Science Video

用游戏里的动作解释一个科学现象。血管破了，先看血小板赶来堵缺口，再看纤维蛋白织网加固。电子过不了墙，就让玩家试着换一堵更薄的墙。

[**下载完整 Skill**](packages/arcade-science-video.zip) · [**查看发布包**](https://github.com/appleboluo/arcade-science-video/releases/latest) · [**浏览源码**](arcade-science-video) · [**科学资料**](arcade-science-video/references/body.md)

| 血管止血 | 白细胞追击 | 红细胞送氧 | 气道清灰 | 瞳孔调光 |
|:---:|:---:|:---:|:---:|:---:|
| ![血管止血](screenshots/01-clot.png) | ![白细胞追击](screenshots/02-neutrophil.png) | ![红细胞送氧](screenshots/03-oxygen.png) | ![气道清灰](screenshots/04-cilia.png) | ![瞳孔调光](screenshots/05-pupil.png) |

## 用智能体生成

下载 [arcade-science-video.zip](https://github.com/appleboluo/arcade-science-video/releases/latest/download/arcade-science-video.zip)。在支持上传技能的客户端导入 ZIP，或把解压后的 `arcade-science-video` 文件夹放进客户端的技能目录。确认里面第一层能看到 `SKILL.md`。需要能运行 Python 和 FFmpeg 的本地环境。

> 用像素街机科普 Skill 做一条白细胞吞细菌的短片。直接用人体小队第 2 关，导出竖屏视频和封面。

内含七个可运行的示例。新题由具备代码能力的智能体改写关卡。复现内置动画无需调用付费视频生成模型，智能体自身的用量取决于平台。

## 直接跑源码

在仓库根目录运行。已测试 macOS、Python 3.9、Pillow 11.3、NumPy 2.0。请准备带 libx264 和 AAC 的 FFmpeg，将其放进 PATH。也可通过环境变量 `ARCADE_CJK` 指定中文字体。其他系统的字体和运行环境需自行适配。

```sh
python3 -m pip install -r requirements.txt
python3 arcade-science-video/scripts/create.py output/body --template body
python3 output/body/code/render.py
python3 output/body/code/verify.py
python3 output/body/code/demo.py
```

在 `output/body/成片` 下可得到 5 条各 14.4 秒的竖屏视频、5 张封面、72 秒合集和 14 秒快剪。只想生成白细胞这一关时，创建项目后运行 `python3 output/body/code/render.py 2` 即可。全套校验和快剪可跳过。创建命令需要新的项目路径，重新渲染会覆盖该项目中的同名输出。

## 另两种玩法

| 量子隧穿 · 30.4 秒 | 回声测距 · 24 秒 |
|:---:|:---:|
| <img src="screenshots/06-tunneling.png" width="245" alt="量子隧穿回放"> | <img src="screenshots/07-echo.png" width="245" alt="回声往返路程"> |
| 薄墙和厚墙，穿过哪一堵的机会更大？ | 算距离，为什么要把往返路程除以二？ |

```sh
python3 arcade-science-video/scripts/create.py output/echo --template echo
python3 output/echo/code/render.py
python3 output/echo/code/verify.py
```

把示例中的 `echo` 换成 `tunneling` 即可生成量子隧穿。新建项目时加 `--no-music` 可仅保留动作音效。默认复用 Sound 生成的原创配乐。角色和画面由代码绘制，体内过程、时间及比例经过简化，供科普演示。

## 文件在哪

- [五关源码](arcade-science-video/assets/body) · [共享绘图与声音](arcade-science-video/assets/base) · [关卡设计](arcade-science-video/references/levels.md)
- [七张实际视频截图](screenshots) · [七张封面](covers) · [可导入安装包](packages)

菠萝科技 · BOLUO
