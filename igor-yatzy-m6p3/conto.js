/* Yatzy con Igor · account di Igor Time (facoltativo): serve solo per entrare col proprio nome. Non scrive niente. */
import{initializeApp}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js';
import{getAuth,onAuthStateChanged,GoogleAuthProvider,signInWithPopup,signInWithRedirect,signInWithEmailAndPassword,signOut}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import{getFirestore,doc,getDoc}from'https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js';
const app=initializeApp({apiKey:"AIzaSyBcUoKJT0s_kHpydzjr5qIsxh5AXTurw-0",authDomain:"igortime-f69b3.firebaseapp.com",projectId:"igortime-f69b3",storageBucket:"igortime-f69b3.firebasestorage.app",messagingSenderId:"191774217559",appId:"1:191774217559:web:1604f911cbb70652321a12"});
const auth=getAuth(app),db=getFirestore(app);try{auth.useDeviceLanguage()}catch(e){}
export const ascolta=cb=>onAuthStateChanged(auth,async u=>{if(!u)return cb(null);let d={};try{const s=await getDoc(doc(db,'users',u.uid));if(s.exists())d=s.data()}catch(e){}if(auth.currentUser===u)cb({nome:String(d.nick||u.displayName||'').slice(0,16),dati:d})});
export async function google(){const p=new GoogleAuthProvider();try{await signInWithPopup(auth,p)}catch(e){if(e.code==='auth/popup-blocked'||e.code==='auth/operation-not-supported-in-this-environment')return signInWithRedirect(auth,p);throw e}}
export const entra=(m,p)=>signInWithEmailAndPassword(auth,m,p);
export const esci=()=>signOut(auth);
