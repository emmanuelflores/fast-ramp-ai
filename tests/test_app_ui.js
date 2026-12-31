// DOM stand-in driving the actual local HTTP app. No browser-rendering claim.
const assert = require("node:assert/strict");
const {spawn} = require("node:child_process");
const {createInterface} = require("node:readline");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const vm = require("node:vm");
const root = path.resolve(__dirname, "..");
class Element {
  constructor(tag) {this.tagName=tag;this.children=[];this.listeners={};this.attrs={};this.dataset={};this.style={};this.hidden=false;this.value="";this.checked=false;this._text="";}
  set textContent(v){this._text=String(v);this.children=[]}
  get textContent(){return this._text+this.children.map(c=>c.textContent).join("")}
  append(...nodes){for(const n of nodes){assert(n instanceof Element);this.children.push(n);if(this.tagName==="select" && this.children.length===1)this.value=n.value}}
  prepend(...nodes){assert(nodes.every(n=>n instanceof Element));this.children.unshift(...nodes)}
  replaceChildren(...nodes){this._text="";this.children=[];this.append(...nodes)}
  setAttribute(k,v){this.attrs[k]=String(v)}
  addEventListener(k,fn){this.listeners[k]=fn}
  select(){}
  async trigger(k){if(this.listeners[k])await this.listeners[k]({preventDefault(){}})}
}
const all=(n)=>[n,...n.children.flatMap(all)];
async function wait(fn){for(let i=0;i<100;i++){const t=fn();if(t)return t;await new Promise(r=>setTimeout(r,30))}throw Error("UI state did not arrive")}
(async()=>{
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"fastramp-ui-"));
  const proc=spawn(process.env.PYTHON||"python3",[path.join(root,"fastramp_app.py"),"--no-browser","--sessions-dir",path.join(tmp,"sessions")],{stdio:["ignore","pipe","inherit"]});
  let closed=false;
  proc.on("exit",()=>{closed=true});
  try{
    const rl=createInterface({input:proc.stdout});
    let url;
    for await(const line of rl){if(line.startsWith("http://127.0.0.1:")){url=new URL(line);break}}
    assert(url);
    const ids={notice:new Element("div"),content:new Element("div"),homeButton:new Element("button"),quitButton:new Element("button")},nav=new Element("nav");
    const document={createElement:t=>new Element(t),getElementById:id=>ids[id],querySelector:sel=>sel==="nav"?nav:null};
    let clipboard="";
    const context={document,location:{pathname:url.pathname},fetch:(p,o)=>fetch(new URL(p,url.origin),{...o,headers:{...o.headers,Origin:url.origin}}),
      navigator:{clipboard:{writeText:async v=>{clipboard=v}}},window:{addEventListener(){},confirm(){return true}},Date,Math,console};
    const html=fs.readFileSync(path.join(root,"app.html"),"utf8");
    const script=html.match(/<script nonce="__SCRIPT_NONCE__">([\s\S]*?)<\/script>/)[1];
    vm.runInNewContext(script,context);
    const nodes=()=>all(ids.content);
    const button=label=>nodes().find(n=>n.tagName==="button"&&n.textContent.includes(label));
    const field=label=>nodes().find(n=>n.attrs["aria-label"]===label);
    const click=async label=>{await (await wait(()=>button(label))).trigger("click")};
    const input=async(label,value)=>{const n=await wait(()=>field(label));n.value=value;await n.trigger("input")};
    await click("A new technology");
    await input("Your starting point","Invented prior experience with digital products.");
    await click("Save and start coaching");
    await click("Copy coaching request");
    assert(clipboard.includes("Invented prior experience"));
    const lab=nodes().find(n=>n.tagName==="a"&&n.textContent==="Open store practice lab");
    assert(lab && lab.href===url.pathname+"lab");
    await input("Paste the AI reply","Scripted coach: describe your practice.");
    await click("Save reply and continue");
    // A structured claim is learner-proposed, and there is no default status.
    let type=await wait(()=>nodes().find(n=>n.id==="response-type"));
    type.value="claim";await type.trigger("change");
    const status=await wait(()=>field("Status"));
    assert.equal(status.value,"");
    status.value="unknown";await status.trigger("input");
    await input("Claim","Actual commercial result.");
    await input("Basis","No measured evidence.");
    await input("Next check","Synthetic comparison.");
    await click("Save my response");
    await input("Paste the AI reply","Scripted coach: perform the practice.");
    await click("Save reply and continue");
    // Change response kind, use an existing free-text record.
    type=await wait(()=>nodes().find(n=>n.id==="response-type"));
    type.value="practice";await type.trigger("change");
    await input("Your response","Scripted practice observation.");
    await click("Save my response");
    await wait(()=>button("Copy coaching request"));
    // The Home button exposes a resumable session, with no path selection.
    await ids.homeButton.trigger("click");
    await click("Resume");
    await input("Paste the AI reply","Scripted coach: make a recommendation.");
    await click("Save reply and continue");
    type=await wait(()=>nodes().find(n=>n.id==="response-type"));
    type.value="decision";await type.trigger("change");
    await input("Your response","Scripted fictional decision: test, subject to review.");
    await click("Save my response");
    await click("Start independent exercise");
    await input("Your response","Scripted transfer response; no real human evidence.");
    assert(!button("Copy coaching request"));
    await click("Submit my response");
    await click("Copy independent review request");
    assert(clipboard.includes("Scripted transfer response; no real human evidence."));
    await ids.quitButton.trigger("click");
    await wait(()=>ids.content.textContent.includes("Fast Ramp AI is closed"));
    await wait(()=>closed);
    console.log("PASS: local UI DOM stand-in, case choice, first response, clipboard, coach reply, practice, resume, decision, transfer, review and quit.");
  }finally{
    if(!closed)proc.kill();
    fs.rmSync(tmp,{recursive:true,force:true});
  }
})().catch(e=>{console.error(e);process.exitCode=1});
