# 人体小队 · 5 个可复现的像素街机案例

S 是本技能目录。OUT 是工作区里尚不存在的目录。用实际路径替换。按 production.md 配置 Python 3.9+、Pillow、NumPy、中文字体及 FFmpeg。脚本使用本地代码、动作音效和随包的 Sound 原创配乐，复现无需调用视频生成服务。

```sh
python3 "S/scripts/create.py" "OUT" --template body
python3 "OUT/code/render.py"
python3 "OUT/code/verify.py"
python3 "OUT/code/demo.py"
```

默认在 OUT/成片 导出 5 条 1080 × 1920、30 帧/秒的 MP4、5 张封面和 72 秒合集。verify.py 检查五条与合集逐帧一致、音频、闪帧，在 OUT/checks 查看 review.jpg 和当次标记的异常候选。demo.py 另输出 14 秒五例快剪，供介绍 Skill 时使用，完成后另检查快剪。只要单关时给 render.py 追加关号 1 至 5，例如 render.py 2。单关只检查对应成片，项目中没有全部五关时不要运行全套 verify.py。已有项目重渲前另存副本。

1. 血管止血。小血管收缩、血小板聚集、纤维蛋白网加固。演示体内机制，不代表所有出血都能自行停止。[美国国立心肺血液研究所](https://www.nhlbi.nih.gov/health/clotting-disorders/how-blood-clots)
2. 白细胞追击。展示中性粒细胞趋化、包裹及分解细菌。白细胞有多种，不能将这个例子推广到所有白细胞。[克利夫兰诊所](https://my.clevelandclinic.org/health/body/22313-neutrophils) [中性粒细胞综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC4804478/)
3. 红细胞送氧。蓝色双球表示氧气，贴在角色旁代表氧气与红细胞内的血红蛋白结合，闪电表示能量。[美国国立心肺血液研究所](https://www.nhlbi.nih.gov/health/lungs/breathing-benefits)
4. 气道清灰。黏液捕获颗粒，纤毛把黏液送往咽喉，画面右边代表咽喉。[MedlinePlus](https://medlineplus.gov/ency/imagepages/19533.htm)
5. 瞳孔调光。虹膜内肌肉改变瞳孔大小，调节进光量。[克利夫兰诊所](https://my.clevelandclinic.org/health/body/24317-pupil-of-the-eye)

画面是拟人化科普，比例和时间经过简化。console.py 负责原创向导、界面、口令和切点。cells.py 包含前三关。movie.py 包含后两关和镜头调度。events.py 按帧触发音效。改题时同时改动作、口令和音效，注意单关 432 帧，指令切点为 0、60、144、228、312、372。不要把本关时长解释为真实生理反应所需时间。
