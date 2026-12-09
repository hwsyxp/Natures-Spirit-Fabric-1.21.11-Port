# 自然之灵（Nature’s Spirit）· Fabric 1.21.11 移植

原作为 Team Hibiscus 的 Nature’s Spirit，基线为 2.2.6。原版素材由组装者从作者锁定提交获取。移植增量收录已编译的适配类和新增或修改的数据，另附 Java 源码和上游分项许可。

1. 下载作者的[锁定源码 ZIP](https://codeload.github.com/Team-Hibiscus/NaturesSpiritFabric/zip/a50291304b703a39dd93c98ffd8abe70cf866a1d)，保存为 `upstream.zip`。
2. 下载[官方 Forge Config API Port 21.11.1](https://cdn.modrinth.com/data/ohNO6lps/versions/uXrWPsCu/ForgeConfigAPIPort-v21.11.1-mc1.21.11-Fabric.jar)，保存为 `dependency.jar`。组装工具只提取内嵌的两个 NightConfig 库。
3. 在本目录用 Python 3.11 或更高版本执行以下命令。

```sh
python 组装JAR.py upstream.zip dependency.jar
```

目标 JAR 的 SHA-256 为 `5ec936dcdf91b910b02d3f234bc79bbbf2c1d179067a8b2d17a6c2974b858386`。脚本在写入前验证两个输入，随后逐个校验全部 8,162 个归档成员。

离线测试覆盖 Fabric 公共入口和客户端注册入口、771 个方块、710 个物品、825 份本体配方、51 个生物群系和 TerraBlender 的 5 个区域。加装 Arts & Crafts 1.6.0-beta 与 JinxedLib 1.0.5 后，已核验 774 个方块、713 个物品及另 5 份漂白白垩配方。游戏内运行待验收。

原作者为 Team Hibiscus。[固定版本与原作说明](https://github.com/Team-Hibiscus/NaturesSpiritFabric/tree/a50291304b703a39dd93c98ffd8abe70cf866a1d)
