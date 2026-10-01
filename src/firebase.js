import { initializeApp } from 'firebase/app';
import { getAuth, signInWithEmailAndPassword, createUserWithEmailAndPassword, signOut, onAuthStateChanged } from 'firebase/auth';
import { getFirestore, doc, setDoc, getDoc, collection, query, where, getDocs, addDoc, updateDoc } from 'firebase/firestore';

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
