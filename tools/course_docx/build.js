// Builds the Word file from data.json (made by prep.py). Usage: cd tools/course_docx && python3 prep.py && node build.js <out.docx>
const fs=require('fs');
const d=require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,ExternalHyperlink,Table,TableRow,TableCell,WidthType,ShadingType,
 AlignmentType,LevelFormat,PageBreak,Footer,Header,PageNumber,TableOfContents,BorderStyle}=d;
const data=JSON.parse(fs.readFileSync('data.json'));
const GREEN='0B6E5F', SOFT='E7F2EF', TINT='F3F6F5', INK='12202E';
const FONT='Arial';
const W=12240-2*1440; // content width DXA
function runs(rs,base={}){
  const out=[];
  for(const r of rs){
    if(!r.t) continue;
    const tr=new TextRun({text:r.t,bold:r.b||base.bold,italics:r.i||base.italics,color:r.link?GREEN:base.color,underline:r.link?{}:undefined,font:FONT,size:base.size});
    out.push(r.link?new ExternalHyperlink({link:r.link,children:[tr]}):tr);
  }
  return out;
}
const calloutProps={shading:{type:ShadingType.CLEAR,color:'auto',fill:SOFT},
  border:{left:{style:BorderStyle.SINGLE,size:18,color:GREEN,space:8}},indent:{left:240,right:240}};
function blockEls(b){
  const extra=b.callout?calloutProps:{};
  if(b.kind==='p') return [new Paragraph({children:runs(b.runs),spacing:{after:120},...extra})];
  if(b.kind==='h3') return [new Paragraph({heading:HeadingLevel.HEADING_3,children:runs(b.runs)})];
  if(b.kind==='li') return [new Paragraph({children:runs(b.runs),numbering:{reference:b.ordered?'num':'bullets',level:Math.min(b.level,1),instance:undefined},spacing:{after:60},...extra})];
  if(b.kind==='table'){
    const ncol=Math.max(...b.rows.map(r=>r.length)); const cw=Math.floor(W/ncol); const widths=Array(ncol).fill(cw); widths[ncol-1]=W-cw*(ncol-1);
    const rows=b.rows.map((r,ri)=>new TableRow({tableHeader:ri===0&&r.every(c=>c.head),children:Array.from({length:ncol},(_,ci)=>{const c=r[ci]||{runs:[],head:false};
      return new TableCell({width:{size:widths[ci],type:WidthType.DXA},margins:{top:60,bottom:60,left:100,right:100},
        shading:c.head?{type:ShadingType.CLEAR,color:'auto',fill:GREEN}:(ri%2===0?{type:ShadingType.CLEAR,color:'auto',fill:TINT}:undefined),
        children:[new Paragraph({children:runs(c.runs,c.head?{bold:true,color:'FFFFFF',size:19}:{size:19})})]})})}));
    return [new Table({width:{size:W,type:WidthType.DXA},columnWidths:widths,rows}),new Paragraph({spacing:{after:120},children:[]})];
  }
  return [];
}
const children=[];
// Title page
children.push(new Paragraph({spacing:{before:2400,after:200},children:[new TextRun({text:'CALCITAX ADVISORS · SURREY, BC',bold:true,color:GREEN,font:FONT,size:24})]}));
children.push(new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun({text:'Learn to invest',font:FONT})]}));
children.push(new Paragraph({spacing:{after:240},children:[new TextRun({text:'A free course for Canadians: all 19 lessons',font:FONT,size:32,color:'44546A'})]}));
children.push(new Paragraph({spacing:{after:120},children:[new TextRun({text:'Review copy for Varun Arora and Priyanka Puri · Prepared '+new Date().toLocaleDateString('en-CA',{timeZone:'America/Vancouver',year:'numeric',month:'long',day:'numeric'}),font:FONT,size:22})]}));
const totalWords0=data.lessons.reduce((a,l)=>a+l.words,0);
for(const t of [
 'This document contains all 19 lessons of the Learn to invest course. Lesson 1 is already live on calcitax.com. Lessons 2 to 19 are drafts: they will be published one by one on the website on the alternate-day schedule.',
 'Every figure, rate, limit and date in these drafts was checked against sources read on November 29, 2026 (mostly CRA, FCAC, the B.C. Securities Commission, CIRO and other regulators). Before each lesson goes live, it will be re-checked against that day’s sources, so a few figures may change by then (for example, new limits for 2027).',
 'Links to other lessons are shown as plain text until those lessons are published. Links to pages already on our website are clickable.',
 `About ${Math.round(totalWords0/1000)},000 words in the main text (folded "Go deeper" sections not counted). If you would like any lesson changed, shortened or dropped, tell us before its publishing date.`]){
  children.push(new Paragraph({spacing:{after:160},children:[new TextRun({text:t,font:FONT,size:22})]}));
}
children.push(new Paragraph({children:[new PageBreak()]}));
children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun({text:'Contents: the course plan',font:FONT})]}));
for(const lv of data.plan.levels){
  children.push(new Paragraph({heading:HeadingLevel.HEADING_3,children:[new TextRun({text:lv.name,font:FONT})]}));
  for(const l of lv.lessons){
    const L=data.lessons.find(x=>x.n===l.n); const done=L&&L.live?'live on calcitax.com':'draft';
    children.push(new Paragraph({numbering:{reference:'bullets',level:0},spacing:{after:60},children:[new TextRun({text:`Lesson ${l.n}: `,bold:true,font:FONT}),new TextRun({text:`${l.title} `,font:FONT}),new TextRun({text:`(${done})`,italics:true,color:'6A7A8A',font:FONT})]}));
  }
}
for(const l of data.lessons){
  children.push(new Paragraph({children:[new PageBreak()]}));
  children.push(new Paragraph({spacing:{after:60},children:[new TextRun({text:`LESSON ${l.n} OF 19${l.live?' · LIVE':' · DRAFT'}${l.audience==='business'?' · FOR BUSINESS OWNERS':''}`,bold:true,color:'B07A1A',font:FONT,size:20})]}));
  children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun({text:`Lesson ${l.n}: ${l.title}`,font:FONT})]}));
  children.push(new Paragraph({spacing:{after:160},children:[new TextRun({text:l.lead,italics:true,font:FONT,color:'33445A'})]}));
  if(l.figures_for) children.push(new Paragraph({spacing:{after:120},children:[new TextRun({text:`Figures for ${l.figures_for}`,font:FONT,size:18,color:'6A7A8A'})]}));
  children.push(new Paragraph({...calloutProps,spacing:{after:60,before:60},children:[new TextRun({text:l.quick?'The 1-minute version':'In short',bold:true,color:GREEN,font:FONT})]}));
  if(l.quick) children.push(new Paragraph({...calloutProps,spacing:{after:80},children:[new TextRun({text:l.quick,font:FONT})]}));
  for(const k of l.key_points) children.push(new Paragraph({...calloutProps,numbering:{reference:'bullets',level:0},spacing:{after:40},children:[new TextRun({text:k,font:FONT})]}));
  children.push(new Paragraph({spacing:{after:120},children:[]}));
  for(const s of l.sections){
    children.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:[...(s.deeper?[new TextRun({text:'Go deeper: ',font:FONT,color:'B07A1A'})]:[]),new TextRun({text:s.heading,font:FONT})]}));
    if(s.deeper) children.push(new Paragraph({spacing:{after:80},children:[new TextRun({text:'(On the website this section is folded; readers click to open it.)',italics:true,size:18,color:'6A7A8A',font:FONT})]}));
    for(const b of s.blocks) children.push(...blockEls(b));
  }
  children.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun({text:'Where we can help: '+l.cta_heading,font:FONT})]}));
  children.push(new Paragraph({...calloutProps,spacing:{after:200},children:[new TextRun({text:l.cta_text,font:FONT})]}));
  children.push(new Paragraph({heading:HeadingLevel.HEADING_3,children:[new TextRun({text:'Sources',font:FONT})]}));
  for(const s of l.sources) children.push(new Paragraph({numbering:{reference:'bullets',level:0},spacing:{after:40},children:[
    new TextRun({text:s.title+': ',font:FONT,size:18}),new ExternalHyperlink({link:s.url,children:[new TextRun({text:s.url,font:FONT,size:18,color:GREEN,underline:{}})]})]}));
}
const doc=new Document({
  creator:'Calcitax Advisors',title:'Learn to invest: all 19 lessons',
  styles:{default:{document:{run:{font:FONT,size:22,color:INK}}},
    paragraphStyles:[
      {id:'Title',name:'Title',basedOn:'Normal',run:{font:FONT,size:64,bold:true,color:INK},paragraph:{spacing:{before:0,after:120},keepNext:true}},
      {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:34,bold:true,color:INK},paragraph:{spacing:{before:120,after:160},keepNext:true,outlineLevel:0}},
      {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:27,bold:true,color:GREEN},paragraph:{spacing:{before:280,after:120},keepNext:true,outlineLevel:1}},
      {id:'Heading3',name:'Heading 3',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:FONT,size:23,bold:true,color:INK},paragraph:{spacing:{before:200,after:80},keepNext:true,outlineLevel:2}},
    ]},
  numbering:{config:[
    {reference:'bullets',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:600,hanging:300}}}},
                                 {level:1,format:LevelFormat.BULLET,text:'◦',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:1080,hanging:300}}}}]},
    {reference:'num',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:600,hanging:340}}}},
                             {level:1,format:LevelFormat.LOWER_LETTER,text:'%2)',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:1080,hanging:340}}}}]}]},
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1440,bottom:1440,left:1440,right:1440}}},
    headers:{default:new Header({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({text:'Calcitax Advisors · Learn to invest (review copy)',font:FONT,size:16,color:'6A7A8A'})]})]})},
    footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({children:['Page ',PageNumber.CURRENT],font:FONT,size:16,color:'6A7A8A'})]})]})},
    children}]
});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(process.argv[2]||'Calcitax-Learn-to-Invest-All-19-Lessons.docx',b);console.log('ok')});
