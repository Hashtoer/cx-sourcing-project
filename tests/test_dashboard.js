"use strict";
// Minimal DOM test harness: verifies JavaScript filtering/rendering logic without
// depending on a browser binary. Full browser rendering should also be checked locally.
const fs=require("node:fs"), vm=require("node:vm"), assert=require("node:assert/strict");
const html=fs.readFileSync("dashboard.html","utf8");
const data=html.match(/<script id="companyData" type="application\/json">([\s\S]*?)<\/script>/)[1];
const js=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
const elements={};
function elem(id){
 if(!elements[id])elements[id]={value:"",checked:false,innerHTML:"",textContent:"",open:false,options:[],listeners:{},add(o){this.options.push(o)},addEventListener(e,cb){this.listeners[e]=cb},showModal(){this.open=true},close(){this.open=false}};
 return elements[id];
}
elem("companyData").textContent=data;
elem("sort").value="priority";
const storage=new Map();
const context=vm.createContext({document:{getElementById:elem},localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)},Option:function(text,value){this.text=text;this.value=value},console});
vm.runInContext(js,context);
const evaluate=s=>vm.runInContext(s,context);
assert.equal(evaluate("filtered().length"),22);
const laneContainer = elem("lanes");
const allCompanies = {classList: new Set(["active"]), setAttribute(name, value) { this[name] = value; }};
const diligence = {
  dataset: {lane: "Diligence queue"},
  classList: new Set(),
  setAttribute(name, value) { this[name] = value; }
};
allCompanies.classList.remove = allCompanies.classList.delete.bind(allCompanies.classList);
laneContainer.querySelector = () => allCompanies;
laneContainer.listeners.click({target: {closest: () => diligence}});
assert.equal(allCompanies.classList.has("active"), false);
assert.equal(allCompanies["aria-pressed"], "false");
assert.equal(diligence.classList.has("active"), true);
assert.equal(diligence["aria-pressed"], "true");
assert.equal(evaluate("filtered().length"),10);
assert.match(elem("rows").innerHTML,/Maven AGI/);
evaluate('showDetail("Maven AGI")');
assert.match(elem("detailContent").innerHTML,/Rho/);
assert.equal(elem("detail").open,true);
evaluate('toggle("Maven AGI"); $("shortOnly").checked=true; render()');
assert.equal(evaluate("filtered().length"),1);
assert.equal(evaluate("filtered()[0].company"),"Maven AGI");
evaluate('selectedLane=""; $("shortOnly").checked=false; $("search").value="Retell"; render()');
assert.equal(evaluate("filtered().length"),1);
evaluate('$("search").value=""; $("segment").value="Commerce CX"; render()');
assert.equal(evaluate("filtered().length"),4);
assert.equal(elem("export").disabled, false);
evaluate('$("search").value="no matching company"; render()');
assert.equal(elem("export").disabled, true);
assert.match(elem("rows").innerHTML, /No companies match these filters/);
assert.equal(evaluate('csvValue("say \\"hi\\"")'),'"say ""hi"""');
console.log("Dashboard JavaScript logic checks passed (DOM harness).");
