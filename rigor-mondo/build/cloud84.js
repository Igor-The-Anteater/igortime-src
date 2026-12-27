/* Igor Soccer Stars · account di Igor Time (stesso progetto Firebase dell'isola e di Igor Tune).
 Qui c'è solo il collegamento: tutto sta in users/<uid>/rigor/…; cosa salvare e quando lo decide il gioco (EXTRA 84). */
import{initializeApp}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js';
import{getAuth,onAuthStateChanged,GoogleAuthProvider,signInWithPopup,signInWithRedirect,createUserWithEmailAndPassword,signInWithEmailAndPassword,sendPasswordResetEmail,updateProfile,signOut}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import{getFirestore,doc,setDoc,deleteDoc,getDocFromServer,getDocsFromServer,collection,runTransaction}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js';
const app=initializeApp({apiKey:"AIzaSyBcUoKJT0s_kHpydzjr5qIsxh5AXTurw-0",authDomain:"igortime-f69b3.firebaseapp.com",projectId:"igortime-f69b3",storageBucket:"igortime-f69b3.firebasestorage.app",messagingSenderId:"191774217559",appId:"1:191774217559:web:1604f911cbb70652321a12"});
const auth=getAuth(app),db=getFirestore(app);try{auth.useDeviceLanguage()}catch(e){}
const wait=(p,ms)=>Promise.race([p,new Promise((_,no)=>setTimeout(()=>no({code:'tempo'}),ms||15000))]);
const RC={user:null,ready:false,err:'',subs:new Set(),
 on(cb){this.subs.add(cb);if(this.ready)cb(this.user)},
 async google(){const p=new GoogleAuthProvider();try{await signInWithPopup(auth,p)}catch(e){if(e.code==='auth/popup-blocked'||e.code==='auth/operation-not-supported-in-this-environment')return signInWithRedirect(auth,p);throw e}},
 login:(m,p)=>signInWithEmailAndPassword(auth,m,p),
 async register(m,p,n){const r=await createUserWithEmailAndPassword(auth,m,p);if(n)try{await updateProfile(r.user,{displayName:n})}catch(e){}return r},
 reset:m=>sendPasswordResetEmail(auth,m),logout:()=>signOut(auth),
 ref(id){return doc(db,'users',this.user.uid,'rigor',id)},
 async list(){const q=await wait(getDocsFromServer(collection(db,'users',this.user.uid,'rigor')),25000),m=new Map();q.forEach(d=>m.set(d.id,d.data()));return m},
 async put(id,o,merge){try{await wait(setDoc(this.ref(id),o,merge?{merge:true}:{}));this.err='';return true}catch(e){this.err=e&&e.code||'err';return false}},
 async putNew(id,o,base){const ref=this.ref(id);return wait(runTransaction(db,async tx=>{const c=await tx.get(ref),t=c.exists()&&c.data().meta&&+c.data().meta.t||0;if(t!==base&&t!==o.meta.t)return'old';tx.set(ref,o);return'ok'}),25000)},
 async putIf(id,o,base){const ref=this.ref(id);return wait(runTransaction(db,async tx=>{const c=await tx.get(ref),t=c.exists()&&+c.data().t||0;if(t!==base)return'old';tx.set(ref,o);return'ok'}),25000)},
 async del(id){try{await wait(deleteDoc(this.ref(id)));this.err='';return true}catch(e){this.err=e&&e.code||'err';return false}},
 /* quali giochi sono attivi su questo account: si guarda e basta, non si crea niente */
 async sys(){const u=this.user.uid,g=async(...p)=>{try{const s=await wait(getDocFromServer(doc(db,...p)));return s.exists()?s.data():null}catch(e){return null}},[i,t]=await Promise.all([g('users',u),g('users',u,'tune','state')]);return{isola:!!(i&&(i.at||i.farm)),tune:!!t,nick:String(i&&i.nick||t&&t.nick||'').slice(0,14)}}};
onAuthStateChanged(auth,u=>{RC.user=u;RC.ready=true;RC.subs.forEach(cb=>{try{cb(u)}catch(e){console.warn(e)}})});
window.RC=RC;window.dispatchEvent(new Event('rigorcloudready'));
