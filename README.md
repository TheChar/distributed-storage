# distributed-storage
A distributed storage system proof of concept to lay the foundations of my server cloud drive

---
## Initial Layers

#### 1. API Layer
This is responsible for external exposure of uploading / downloading API endpoints.
This will eventually expand to include endpoints for renaming and accomplishing other client-side tasks

#### 2. Metadata Layer
This is responsible for the metadata database that tracks who owns what files, and what the hashes are for the chunks necessary to rebuild the file on download

#### 3. Storage Nodes
Attach as many storage drives to the system as desired. Files are split into chunks and stored in individual nodes. For this proof of concept, the storage nodes are simple web servers that can store and fetch data chunks. On retrieval, hashing is used to validate that the chunk wasn't corrupted

---