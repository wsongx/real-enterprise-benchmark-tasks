import fs from "node:fs/promises";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const inputPath = String.raw`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6\ZK-028\input\materials\ZKHW-AI应用-管理运营\files\28e6053666_合作平台半成品采购（适用时）\通知办理入库\生产完工入库通知单\2026.07.28-ZKC1075S生产完工入库通知单.xlsx`;
const outputPath = String.raw`D:\project\benchmark测试\执行\Codex\gpt-5.6-sol-xhigh\20261130-170054-f07073f6\ZK-028\logs\xlsx-inspect\inspection.ndjson`;

const blob = await FileBlob.load(inputPath);
const workbook = await SpreadsheetFile.importXlsx(blob);
const inspection = await workbook.inspect({
  kind: "workbook,sheet,table,region,formula,drawing",
  maxChars: 20000,
  tableMaxRows: 60,
  tableMaxCols: 20,
  tableMaxCellChars: 200,
  options: { maxResults: 300 },
});
await fs.writeFile(outputPath, inspection.ndjson, "utf8");
console.log(inspection.ndjson);
