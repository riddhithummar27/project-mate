import { initializeApp } from 'firebase/app';
import { getAuth, signInWithEmailAndPassword, createUserWithEmailAndPassword, signOut, onAuthStateChanged, GithubAuthProvider, GoogleAuthProvider, signInWithPopup } from 'firebase/auth';
import { getFirestore, doc, setDoc, getDoc, collection, query, where, orderBy, limit, getDocs, addDoc, updateDoc } from 'firebase/firestore';

const firebaseConfig = {
  apiKey: "AIzaSyCXg897jTVFen_i_piz2oVMeLsGUPjZ_Vo",
  authDomain: "project-mate-b8afd.firebaseapp.com",
  projectId: "project-mate-b8afd",
  storageBucket: "project-mate-b8afd.firebasestorage.app",
  messagingSenderId: "148441030347",
  appId: "1:148441030347:web:e34638d92743dd43d9c54e",
  measurementId: "G-7VMVZCMZRL"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const db = getFirestore(app);
const githubProvider = new GithubAuthProvider();
const googleProvider = new GoogleAuthProvider();

// Authentication Helpers
export const login = async (email, password) => {
    try {
        const userCredential = await signInWithEmailAndPassword(auth, email, password);
        return userCredential.user;
    } catch (error) {
        throw error;
    }
};

export const signup = async (email, password, name) => {
    try {
        const userCredential = await createUserWithEmailAndPassword(auth, email, password);
        // Create user doc in Firestore
        await setDoc(doc(db, 'users', userCredential.user.uid), {
            name: name,
            email: email,
            role: 'student',
            createdAt: new Date()
        });
        return userCredential.user;
    } catch (error) {
        throw error;
    }
};

export const loginWithGithub = async () => {
    try {
        const result = await signInWithPopup(auth, githubProvider);
        const user = result.user;
        // Check if user document exists, if not create one
        const userDocRef = doc(db, 'users', user.uid);
        const userDocSnap = await getDoc(userDocRef);
        if (!userDocSnap.exists()) {
            await setDoc(userDocRef, {
                name: user.displayName || user.email?.split('@')[0] || 'GitHub User',
                email: user.email,
                role: 'student',
                createdAt: new Date()
            });
        }
        return user;
    } catch (error) {
        throw error;
    }
};


export const loginWithGoogle = async () => {
    try {
        const result = await signInWithPopup(auth, googleProvider);
        const user = result.user;
        const userDocRef = doc(db, 'users', user.uid);
        const userDocSnap = await getDoc(userDocRef);
        if (!userDocSnap.exists()) {
            await setDoc(userDocRef, {
                name: user.displayName || user.email?.split('@')[0] || 'Google User',
                email: user.email,
                role: 'student',
                createdAt: new Date()
            });
        }
        return user;
    } catch (error) {
        throw error;
    }
};

export const logout = () => signOut(auth);

// --- Backend API for Features ---

// 1. Smart Assignment: Create a new project and assign tasks
export const createProject = async (projectData) => {
    return await addDoc(collection(db, 'projects'), {
        ...projectData,
        createdAt: new Date(),
        healthScore: 100 // initial health score
    });
};

// 2. Task Constellation: Get tasks for a project
export const getProjectTasks = async (projectId) => {
    const q = query(collection(db, 'tasks'), where("projectId", "==", projectId));
    const snapshot = await getDocs(q);
    return snapshot.docs.map(doc => ({ id: doc.id, ...doc.data() }));
};

// 3. Emergency SOS: Trigger SOS
export const triggerSOS = async (projectId, userId, reason) => {
    return await addDoc(collection(db, 'emergencies'), {
        projectId,
        reportedBy: userId,
        reason,
        status: 'active',
        createdAt: new Date()
    });
};


export const getLatestProject = async () => {
    try {
        const q = query(collection(db, 'projects'), orderBy('createdAt', 'desc'), limit(1));
        const snapshot = await getDocs(q);
        if(snapshot.empty) return null;
        return { id: snapshot.docs[0].id, ...snapshot.docs[0].data() };
    } catch(err) {
        console.error("Error fetching project:", err);
        return null;
    }
};
