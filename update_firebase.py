import os

file_path = 'src/firebase.js'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

if 'getLatestProject' not in content:
    # Add getLatestProject export
    # Needs orderBy and limit from firebase/firestore
    if 'orderBy' not in content:
        content = content.replace('where,', 'where, orderBy, limit,')
    
    latest_proj_code = '''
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
'''
    content += "\n" + latest_proj_code
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added getLatestProject to firebase.js")
