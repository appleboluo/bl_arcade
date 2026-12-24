# 制作与校验

## 运行

S 指含 SKILL.md 的目录。OUT 为有写权限的工作区下尚不存在的新目录。用当前机器的绝对路径替换示例路径，含空格时保留引号。Windows 也可用 Python 3.9 以上的解释器逐条执行。脚本仅用本机文件。

```sh
python3 -c "import PIL, numpy; print(PIL.__version__,numpy.__version__)"
python3 "S/scripts/create.py" "OUT" --template echo
```

可选模板为 echo 和 tunneling。不要配乐时在创建命令末尾加 --no-music。创建后先改 OUT/code 中该期内容，再运行以下两条命令。

```sh
python3 "OUT/code/render.py"
python3 "OUT/code/verify.py"
```

本机验证环境为 Python 3.9、Pillow 11.3、NumPy 2.0、带 libx264 和 AAC 的 FFmpeg。缺依赖时优先使用本机已有环境，其次在独立虚拟环境安装 Pillow 和 numpy。FFmpeg 放入 PATH 或 ~/.local/bin。默认尝试 macOS 黑体、Windows 微软雅黑、Linux Noto CJK。缺中文字体时设置环境变量 ARCADE_CJK 指向可用中文字体，ARCADE_LATIN 可指定数字字体。预览检查中文方框和裁边。

## 改题

- movie.py 的 frame(f) 画第 f 帧，返回 overlay 的结果。坚持 270×480 像素画布，整数放大为 1080×1920，30 帧每秒。开场与转关硬切，撞击可局部震动数帧。标题置于上方空区，一个镜头最多两行，每行通常不超过 11 个汉字。避免网址、遮挡角色和连续全屏闪光。
- pixels.py 的 canvas 会改变当前绘图目标。临时画精灵后调用 canvas 恢复目标。world.py 管场景、地面和道具，hero.py 管角色、状态栏和摇杆。模板的角色是原创资产。需要不同人物时重新绘制。
- 改 movie.py 的运动函数、数值、手柄和 selfcheck。把发射、抵达、碰撞等关键帧放到共享变量。events.py 的 cues 用这些帧触发对应声音，并返回需压低配乐的帧号。音效函数用秒，帧号除以 FPS。改题时删掉不再对应画面的事件。cover.py 的 save(path) 要同步更换文字和主视觉。
- foley.py 读取项目内的 arcade.wav，缺文件时只有动作音。内置曲为 Sound 生成的 24 秒录音，30.4 秒版重复开头 6.4 秒。若时长变化，调整 frames 和 LENGTH，提供等长的 48 kHz、16 位立体声 PCM WAV 或只做音效。更换音乐需对应检查混音增益和停顿，不能仅改片长。
- render.py 会覆盖该项目内的 video.mp4、cover.png 与同名检查文件。改旧片先另存新项目，技能资源只读。成片使用 H.264 和 AAC，项目源码包括 code 下的 Python 文件及实际使用的 WAV。

## 交付前

先确认渲染退出成功。verify.py 解码全片，检查帧数、异常空帧、音频峰值、关键事件和画面瞬时回跳。检查 checks/review.jpg，打开本次打印数量对应的 inspect-00.jpg 起的复核图，逐一判断是否正常碰撞和转场。若发现花屏、闪回、字幕或计分错乱，修正后重渲重扫。试听开头、关键机制、转场、结尾，能连续听完全片时优先完整试听。没有试听能力时说明只做了哪些检查。不要把候选数量当验收结论。
