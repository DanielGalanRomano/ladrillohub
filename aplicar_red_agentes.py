#!/usr/bin/env python3
"""Uso: python aplicar_red_agentes.py index.html   ->  genera index.nuevo.html
Aplica los cambios de la red de agentes sobre tu index.html actual.
Si un texto ancla no se encuentra, frena y te dice cuál (así no queda a medias)."""
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "index.html"
h = open(src, encoding="utf-8").read()

def rep(old, new, label):
    global h
    if h.count(old) != 1:
        sys.exit("No encontré (o está repetido) el ancla: " + label)
    h = h.replace(old, new)

rep('<title>Ladrillo Hub — Propiedades en CABA</title>',
    '<title>Ladrillo Hub — Red de agentes inmobiliarios</title>', "title")
rep('content="Mapa de propiedades en venta, alquiler y permuta en CABA. Contacto directo por WhatsApp."',
    'content="Ladrillo Hub, red de agentes inmobiliarios. Encontrá el match para tu cliente."', "meta")
rep('<p class="tag">Propiedades en CABA, contacto directo por WhatsApp</p>',
    '<p class="tag">Red de agentes inmobiliarios · Encontrá el match para tu cliente</p>', "tag")
rep('<button class="pill" id="login"></button>',
    '<button class="pill" id="red"><span class="lg">Red de agentes</span><span class="sh">Red</span></button>\n <button class="pill" id="login"></button>', "login btn")
rep('.dlg p{margin:0 0 8px;white-space:pre-wrap}',
    '.dlg p{margin:0 0 8px;white-space:pre-wrap}\n.pc{margin-bottom:10px}.pc b{font:700 15px/1.3 var(--f)}.pc span{margin-top:3px}.pc .btn{margin-top:8px;width:100%}.pc .btn+.btn{margin-top:6px}', "css")
rep('const TERMS_V="2026-11-28.2";', 'const TERMS_V="2026-11-28.3";', "TERMS_V")
rep('paint();if(user){last="";load()}});', 'paint();if(user){last="";load();loadAg()}});', "getSession")
rep('paint();if(ch){last="";load()}});', 'paint();if(ch){last="";load();loadAg()}});', "onAuthStateChange")
rep('if(!edit)s.append(tc.l,ds.l);', 'if(cu)s.append(cu.el);if(!edit)s.append(tc.l,ds.l);', "form consents")
rep('const edit=!!ex,s=shell(edit?"Editar publicación":"Publicar propiedad");placing=true;',
    'const edit=!!ex,s=shell(edit?"Editar publicación":"Publicar propiedad"),cu=ag?colabUI(ex):null;placing=true;', "form head")
rep('if(bad){ms.className="msg err";ms.textContent=bad;return}',
    'const cd=cu?cu.val():null;if(bad||cd===false){ms.className="msg err";ms.textContent=bad||"Revisá la comisión (0 a 10) y el % a compartir (0 a 100).";return}', "form validate")
rep('else{data.user_id=user.id;data.terms_version=TERMS_V;({error}=await sb.from("pins").insert(data))}',
    'else{data.user_id=user.id;data.terms_version=TERMS_V;const r=await sb.from("pins").insert(data).select("id");error=r.error;if(!error)ex={id:r.data&&r.data[0]&&r.data[0].id}}', "insert")
rep('quitarFotos(quitar);closePanel();last="";load()};',
    'if(cu&&ex&&ex.id)await guardarColab(ex.id,op.val()[0]==="venta"?cd:null);quitarFotos(quitar);closePanel();last="";load()};', "after save")
rep('las restantes mantendrán su plena vigencia.',
    'las restantes mantendrán su plena vigencia.\n## 17. Red de agentes\nLa Red de agentes es un espacio para que agentes inmobiliarios y corredores se contacten entre sí. Quien se registra como agente declara contar con las habilitaciones que la normativa aplicable exija para su actividad. Los pedidos de compradores no pueden incluir nombre, teléfono, correo ni ningún dato que identifique al cliente; solo lo que busca (zona, tipo, ambientes y presupuesto). Los datos de contacto de los agentes y los pedidos son visibles únicamente para agentes con sello verificado. El sello verificado habilita el acceso a la red y no garantiza la idoneidad, solvencia ni habilitación del agente. El reparto de comisiones es un acuerdo exclusivo entre los agentes: el Titular no interviene, no cobra porcentaje sobre operaciones, no garantiza el pago ni responde por incumplimientos. Los cálculos de comisión que muestra el Sitio son orientativos. Los pedidos vencen a los 30 días si no se renuevan.', "legal 17")
rep('Publicá únicamente los datos que quieras hacer públicos.',
    'Publicá únicamente los datos que quieras hacer públicos. Si te registrás como agente, tu nombre, celular e inmobiliaria, tus pedidos y los datos de comisión de tus avisos serán visibles para los agentes verificados de la red.', "privacy")

JS = r'''
/* ===== RED DE AGENTES ===== */
// Barrios con su centro aproximado: cada aviso se asigna al barrio más cercano para poder cruzar por zona
const BARR=Object.fromEntries("Agronomía,-34.593,-58.493;Almagro,-34.608,-58.420;Balvanera,-34.609,-58.405;Barracas,-34.642,-58.376;Belgrano,-34.562,-58.456;Boedo,-34.629,-58.418;Caballito,-34.619,-58.443;Chacarita,-34.588,-58.455;Coghlan,-34.560,-58.472;Colegiales,-34.575,-58.449;Constitución,-34.627,-58.385;Flores,-34.628,-58.463;Floresta,-34.631,-58.484;La Boca,-34.635,-58.363;La Paternal,-34.598,-58.468;Liniers,-34.646,-58.521;Mataderos,-34.660,-58.502;Monserrat,-34.612,-58.380;Monte Castro,-34.617,-58.511;Nueva Pompeya,-34.650,-58.412;Núñez,-34.545,-58.463;Palermo,-34.581,-58.425;Parque Avellaneda,-34.649,-58.480;Parque Chacabuco,-34.636,-58.437;Parque Chas,-34.585,-58.481;Parque Patricios,-34.637,-58.399;Puerto Madero,-34.610,-58.363;Recoleta,-34.589,-58.397;Retiro,-34.591,-58.375;Saavedra,-34.553,-58.485;San Cristóbal,-34.623,-58.401;San Nicolás,-34.604,-58.380;San Telmo,-34.621,-58.372;Vélez Sarsfield,-34.632,-58.495;Versalles,-34.632,-58.520;Villa Crespo,-34.600,-58.438;Villa del Parque,-34.605,-58.490;Villa Devoto,-34.600,-58.515;Villa Gral. Mitre,-34.612,-58.468;Villa Lugano,-34.676,-58.470;Villa Luro,-34.636,-58.505;Villa Ortúzar,-34.581,-58.468;Villa Pueyrredón,-34.575,-58.495;Villa Real,-34.622,-58.521;Villa Riachuelo,-34.690,-58.465;Villa Santa Rita,-34.617,-58.480;Villa Soldati,-34.668,-58.440;Villa Urquiza,-34.573,-58.488".split(";").map(s=>{const a=s.split(",");return[a[0],[+a[1],+a[2]]]}));
const zonaDe=p=>{let b="",m=1e9;for(const k in BARR){const d=(BARR[k][0]-p.lat)**2+(BARR[k][1]-p.lon)**2;if(d<m){m=d;b=k}}return b};
let ag=null,colab=new Map();
const VENCE=30*864e5,dias=d=>{const n=Math.floor((Date.now()-new Date(d))/864e5);return n<1?"hoy":"hace "+n+(n===1?" día":" días")};
const gf=()=>{const g=mk("div","grp");return[g,(t,e)=>{const l=mk("label");l.append(mk("span",0,t),e);g.append(l);return e}]};
const numf=(e,a,b)=>{e.type="number";e.step="any";e.min=a;e.max=b;return e};
const waLink=(ph,t)=>"https://wa.me/"+ph+"?text="+encodeURIComponent(t);
const resumen=x=>(TIPO[x.tipo]||"")+(x.ambientes?" "+x.ambientes+"+ amb":"")+" · "+x.zonas.join(", ")+" · hasta "+fmt(x.presupuesto);
const SEL_AG="*,agentes(nombre,phone,inmobiliarias(nombre))";

async function loadAg(){ag=null;colab=new Map();if(!user)return;
 const r=await sb.from("agentes").select("*,inmobiliarias(nombre)").eq("user_id",user.id).maybeSingle();ag=r.data||null;
 if(ag){const c=await sb.from("pin_colab").select("*").eq("user_id",user.id);(c.data||[]).forEach(x=>colab.set(x.pin_id,x))}}
async function guardarColab(id,cd){
 try{if(cd)await sb.from("pin_colab").upsert({pin_id:id,user_id:user.id,com_vendedor:cd.com_vendedor,reparto:cd.reparto});
 else await sb.from("pin_colab").delete().eq("pin_id",id)}catch(e){}
 loadAg()}
// bloque "comparto comisión" dentro del formulario de publicar (solo agentes registrados)
function colabUI(ex){const c=ex&&colab.get(ex.id),w=mk("div"),l=mk("label","ck"),i=mk("input"),[g,f]=gf();i.type="checkbox";i.checked=!!c;
 l.append(i,mk("span",0,"Comparto comisión con colegas (los datos de comisión solo los ven agentes verificados)"));
 const cv=numf(f("Comisión que cobrás al vendedor (%)",mk("input")),0,10),rv=numf(f("% de tu comisión que ofrecés al colega",mk("input")),0,100);
 cv.value=c?c.com_vendedor:2;rv.value=c?c.reparto:50;
 const sh=()=>{g.style.display=i.checked?"":"none"};i.onchange=sh;sh();w.append(l,g);
 return{el:w,val:()=>!i.checked?null:(cv.value===""||rv.value===""||+cv.value<0||+cv.value>10||+rv.value<0||+rv.value>100)?false:{com_vendedor:+cv.value,reparto:Math.round(+rv.value)}}}

async function openRed(){if(!user){login();return}
 await loadAg();if(!ag)return perfil();
 const s=shell("Red de agentes"),tabs=mk("div","est"),body=mk("div"),T=[["Pedidos",pedidos],["Coincidencias",coincidencias],["Mi perfil",null]];
 T.forEach(([t,fn],k)=>{const b=mk("button","seg"+(k?"":" on"),t);b.type="button";b.onclick=()=>{if(!fn)return perfil();[...tabs.children].forEach(x=>x.classList.toggle("on",x===b));body.textContent="";fn(body)};tabs.append(b)});
 tabs.style.marginBottom="14px";s.append(tabs,body);pedidos(body)}

async function perfil(){
 const r=await sb.from("inmobiliarias").select("nombre").order("nombre"),lista=(r.data||[]).map(x=>x.nombre);
 const s=shell(ag?"Mi perfil de agente":"Registrate como agente"),[g,f]=gf();
 const nm=f("Tu nombre",mk("input")),ph=f("Celular con WhatsApp",mk("input")),im=f("Inmobiliaria (elegí o escribí una nueva)",mk("input")),dl=mk("datalist");
 nm.maxLength=40;ph.type="tel";ph.placeholder="11 5555 5555";im.maxLength=60;im.setAttribute("list","dl-inmo");dl.id="dl-inmo";lista.forEach(n=>dl.append(new Option(n)));
 nm.value=ag?ag.nombre:String((user.user_metadata||{}).full_name||"").split(" ")[0];ph.value=ag?ag.phone:"";im.value=ag&&ag.inmobiliarias?ag.inmobiliarias.nombre:"";
 const l=mk("label","ck"),ck=mk("input"),ms=mk("div","msg"),ok=mk("button","btn blk",ag?"Guardar":"Registrarme");ck.type="checkbox";
 l.append(ck,mk("span",0,"Soy agente inmobiliario o corredor, acepto los Términos (sección 17) y me comprometo a no cargar nombre, teléfono ni datos identificables de mis clientes."));
 s.append(mk("p","sub",ag?(ag.verificado?"Sello verificado activo: ya ves pedidos y coincidencias de colegas.":"Sello verificado pendiente. Escribinos a "+EMP.mail+" para activarlo."):"Entrá a la red de colegas: cargá pedidos de tus compradores y encontrá el match."),g,dl);
 if(!ag)s.append(l);s.append(ms,ok);
 if(ag){const bk=mk("button","btn ghost blk","Volver a la red");bk.type="button";bk.style.marginTop="10px";bk.onclick=openRed;s.append(bk)}
 ok.onclick=async()=>{const n=nm.value.trim(),w=waNum(ph.value),i=im.value.trim().replace(/\s+/g," ");
  const bad=!n?"Poné tu nombre.":w.length<12?"Revisá el celular (código de área + número).":i.length<2?"Poné tu inmobiliaria (o Independiente).":(!ag&&!ck.checked)?"Tenés que aceptar las condiciones.":"";
  if(bad){ms.className="msg err";ms.textContent=bad;return}
  ok.disabled=true;ms.className="msg";ms.textContent="Guardando…";
  const r=await sb.rpc("obtener_inmobiliaria",{p_nombre:i}),d={nombre:n,phone:w,inmobiliaria_id:r.data};
  const q=r.error?r:ag?await sb.from("agentes").update(d).eq("user_id",user.id):await sb.from("agentes").insert({...d,user_id:user.id,terms_version:TERMS_V});
  if(q.error){ok.disabled=false;ms.className="msg err";ms.textContent="No se pudo guardar. ¿Corriste la migración SQL de la red de agentes?";return}
  openRed()}}

function pcard(x,mine){const c=mk("div","stat pc"),old=Date.now()-new Date(x.renovado_at)>VENCE,a=x.agentes||{};
 c.append(mk("b",0,resumen(x)),mk("span",0,"Comisión al comprador "+x.com_comprador+"% · ofrece compartir "+x.reparto+"% · actualizado "+dias(x.renovado_at)+(old?" (VENCIDO, renovalo)":"")));
 if(x.nota)c.append(mk("span",0,x.nota));
 if(mine){const r=mk("button","btn ghost sm","Renovar"),z=mk("button","btn red sm","Cerrar pedido");r.type=z.type="button";
  r.onclick=async()=>{await sb.from("pedidos").update({renovado_at:new Date().toISOString()}).eq("id",x.id);openRed()};
  z.onclick=async()=>{if(confirm("¿Cerrar este pedido? Dejará de verse en la red.")){await sb.from("pedidos").update({estado:"cerrado"}).eq("id",x.id);openRed()}};c.append(r,z)}
 else{c.append(mk("span",0,(a.nombre||"Agente")+(a.inmobiliarias?" · "+a.inmobiliarias.nombre:"")));
  if(a.phone){const w=mk("a","btn wa sm","Escribir por WhatsApp");w.href=waLink(a.phone,"Hola "+a.nombre+", vi tu pedido en Ladrillo Hub ("+resumen(x)+"). Tengo una propiedad que puede encajar.");w.target="_blank";w.rel="noopener";c.append(w)}}
 return c}

async function pedidos(b){
 b.append(mk("p","msg","Cargando…"));
 const nuevo=mk("button","btn blk","Cargar pedido de un comprador");nuevo.type="button";nuevo.onclick=pedidoForm;
 const r=await sb.from("pedidos").select(SEL_AG).eq("estado","activo").order("renovado_at",{ascending:false});
 b.textContent="";b.append(nuevo);
 if(r.error){b.append(mk("p","msg err","No se pudieron cargar los pedidos. ¿Corriste la migración SQL de la red de agentes?"));return}
 const all=r.data||[],my=all.filter(x=>x.user_id===user.id),ot=all.filter(x=>x.user_id!==user.id);
 b.append(mk("div","lab","Mis pedidos ("+my.length+")"));my.forEach(x=>b.append(pcard(x,true)));
 b.append(mk("div","lab","Pedidos de colegas"));
 if(!ag.verificado){const n=await sb.rpc("pedidos_activos");b.append(mk("p","sub","Hay "+(n.data||0)+" pedidos activos en la red. El detalle y el contacto de los colegas se habilitan con el sello verificado: escribinos a "+EMP.mail+"."));return}
 if(!ot.length)b.append(mk("p","sub","Todavía no hay pedidos de otros colegas."));
 ot.forEach(x=>b.append(pcard(x,false)))}

function pedidoForm(){const s=shell("Pedido de comprador");
 const tp=chips(TIPOS,false,["depto"]),zn=chips(Object.keys(BARR).map(k=>[k,k]),true,[]),am=chips([["0","Cualquiera"],["1","1+"],["2","2+"],["3","3+"],["4","4+"]],false,["0"]);
 const [g,f]=gf(),pc=numf(f("Presupuesto máximo (USD)",mk("input")),1,1e9),cb=numf(f("Comisión que paga el comprador (%)",mk("input")),0,10),rp=numf(f("% de esa comisión que ofrecés al colega",mk("input")),0,100),ta=f("Requisitos (máx. 200, sin datos del cliente)",mk("textarea"));
 cb.value=4;rp.value=50;ta.maxLength=200;ta.placeholder="Luminoso, con balcón, hasta 20 años. Cliente con crédito aprobado.";
 const ms=mk("div","msg"),ok=mk("button","btn blk","Publicar pedido");
 s.append(mk("p","sub","Solo lo que busca tu cliente. Nunca su nombre ni su teléfono."),mk("div","lab","Tipo de propiedad"),tp.el,mk("div","lab","Zonas (hasta 8)"),zn.el,mk("div","lab","Ambientes mínimos"),am.el,mk("div","lab","Presupuesto y comisión"),g,ms,ok);
 ok.onclick=async()=>{const z=zn.val(),pre=Math.round(+pc.value),n=ta.value.trim();
  const bad=!z.length||z.length>8?"Elegí de 1 a 8 zonas.":!(pre>0)?"Poné el presupuesto máximo.":(cb.value===""||+cb.value<0||+cb.value>10)?"La comisión debe estar entre 0 y 10.":(rp.value===""||+rp.value<0||+rp.value>100)?"El % a compartir debe estar entre 0 y 100.":(/\d[\d\s.\-]{7,}\d/.test(n)||/@/.test(n))?"La nota no puede incluir teléfonos ni mails.":"";
  if(bad){ms.className="msg err";ms.textContent=bad;return}
  ok.disabled=true;ms.className="msg";ms.textContent="Publicando…";
  const {error}=await sb.from("pedidos").insert({user_id:user.id,tipo:tp.val()[0],zonas:z,ambientes:+am.val()[0]||null,presupuesto:pre,com_comprador:+cb.value,reparto:Math.round(+rp.value),nota:n||null});
  if(error){ok.disabled=false;ms.className="msg err";ms.textContent="No se pudo publicar el pedido. ¿Corriste la migración SQL?";return}
  openRed()}}

// cruce: pedido vs aviso (misma zona, tipo, precio dentro del presupuesto y ambientes suficientes)
const encaja=(x,p)=>x.tipo===p.tipo&&p.price<=x.presupuesto&&(p.ambientes||0)>=(x.ambientes||0)&&x.zonas.includes(zonaDe(p));
// reparto: cada agente se queda con su parte de lo propio y recibe lo que el otro ofrece compartir
const repa=(x,c)=>{const cb=+x.com_comprador,cv=+c.com_vendedor,a=cb*(100-x.reparto)/100+cv*c.reparto/100;return{tot:cb+cv,ped:a,pin:cb+cv-a}};
const pct=n=>(Math.round(n*100)/100)+"%";
async function coincidencias(b){
 if(!ag.verificado){b.append(mk("p","sub","El cruce automático de pedidos y propiedades se habilita con el sello verificado. Escribinos a "+EMP.mail+" para activarlo."));return}
 b.append(mk("p","msg","Buscando coincidencias…"));
 const [r1,r2]=await Promise.all([sb.from("pedidos").select(SEL_AG).eq("estado","activo").gte("renovado_at",new Date(Date.now()-VENCE).toISOString()),sb.from("pin_colab").select("*")]);
 b.textContent="";
 const pd=r1.data||[],cl=r2.data||[],by=new Map(pins.map(p=>[p.id,p])),out=[];
 cl.forEach(c=>{const p=by.get(c.pin_id);if(!p||p.estado!=="disponible"||p.operacion!=="venta")return;
  pd.forEach(x=>{if(x.user_id!==c.user_id&&(x.user_id===user.id||c.user_id===user.id)&&encaja(x,p))out.push({x,p,c})})});
 if(!out.length){b.append(mk("p","sub","Todavía no hay coincidencias. Cargá un pedido o publicá una propiedad marcando que compartís comisión con colegas."));return}
 out.forEach(({x,p,c})=>{const mp=x.user_id===user.id,r=repa(x,c),mi=mp?r.ped:r.pin,d=mk("div","stat pc"),a=x.agentes||{};
  d.append(mk("b",0,mp?"Tu pedido encaja con una propiedad":"Tu propiedad encaja con un pedido"),
   mk("span",0,mp?(TIPO[p.tipo]||"")+" · "+zonaDe(p)+" · "+fmt(p.price)+" · "+p.name:resumen(x)+" · "+(a.nombre||"Agente")+(a.inmobiliarias?" ("+a.inmobiliarias.nombre+")":"")),
   mk("span",0,"Comisión total "+pct(r.tot)+" · tu parte "+pct(mi)+" ≈ "+fmt(Math.round(p.price*mi/100))+" · actualizado "+dias(x.renovado_at)));
  const w=mk("a","btn wa sm","Escribir por WhatsApp");w.target="_blank";w.rel="noopener";
  w.href=mp?waLink(p.phone,"Hola "+p.name+", vi tu propiedad en Ladrillo Hub ("+fmt(p.price)+"). Tengo un comprador que encaja, ¿hablamos del reparto?"):waLink(a.phone||"","Hola "+(a.nombre||"")+", tengo una propiedad para tu pedido ("+resumen(x)+"). ¿Hablamos del reparto?");
  d.append(w);
  if(mp&&markers.get(p.id)){const v=mk("button","btn ghost sm","Ver en el mapa");v.type="button";v.onclick=()=>{closePanel();deep=p.id;openDeep()};d.append(v)}
  b.append(d)})}
$("#red").onclick=openRed;
'''
rep('load();setInterval(()=>{if(!document.hidden)load()},60000);', JS + '\nload();setInterval(()=>{if(!document.hidden)load()},60000);', "init")

open("index.nuevo.html", "w", encoding="utf-8").write(h)
print("Listo: index.nuevo.html")
