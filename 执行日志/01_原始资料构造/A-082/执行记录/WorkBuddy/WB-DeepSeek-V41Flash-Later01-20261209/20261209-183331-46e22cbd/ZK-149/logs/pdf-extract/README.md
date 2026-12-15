# PDF 文本提取说明（ZK-149 辅助证据）

- 目标文件：`input/materials/QZKHW-GL-502 不合格品处置管理办法 A.3 2025.07.29.pdf`
- 环境情况：`workbuddy-pdf` CLI 不存在（退出码 127，`$WORKBUDDY_PDF`、skill 内 `bin/windows-x86_64/`、PATH 均无）；本机无 pypdf / pymupdf / pdfplumber / pdftotext。
- 采用方式：`extract2.py` 只读解析 PDF（zlib 解压 FlateDecode 内容流，按各字体 `/ToUnicode` CMap 解码 Type0 Identity-H 双字节码），未修改原文件。
- 提取结果：`QZKHW-GL-502_A.3.text.txt`，9 页，页码注释为 PDF 文件页序。
- 已知限制：第 1 页（封面）存在水印/图章类乱码字符，不影响条款阅读；第 8、9 页为支持性文件清单与流程图标题，正文字数少。表格（表 1）按内容流顺序输出，未做单元格归组，引用表格时以原页为准。
- 关键条款经原文核对：3.1 a/b/c、3.2 a–h、4.1、4.5、表 1“客退品”行。
