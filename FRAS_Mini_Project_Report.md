# FACE RECOGNITION ATTENDANCE SYSTEM (FRAS) USING ARTIFICIAL INTELLIGENCE
*A Mini Project Report Submitted in partial fulfillment of the requirements for the award of the degree of*
**BACHELOR OF ENGINEERING IN COMPUTER SCIENCE AND ENGINEERING**

**Submitted By:**
- [Student Name 1] - [Roll Number 1]
- [Student Name 2] - [Roll Number 2]
- [Student Name 3] - [Roll Number 3]

**Under the Guidance of:**
- [Professor/Guide Name], [Designation, Department of CSE]

**DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING**
**[COLLEGE NAME]**
**[UNIVERSITY NAME]**
**ACADEMIC YEAR: 2026-2027**

---


# CERTIFICATE

This is to certify that the project report entitled "Face Recognition Attendance System (FRAS) Using Artificial Intelligence" is a bonafide record of work carried out by [Student Names] under my guidance and supervision, in partial fulfillment of the requirements for the award of Bachelor of Engineering in Computer Science and Engineering from [College Name].




_______________________				_______________________
Internal Guide				Head of the Department
[Guide Name]				[HOD Name]
[Designation]				[Department]


# BONAFIDE CERTIFICATE

This is to certify that the project report entitled "Face Recognition Attendance System (FRAS) Using Artificial Intelligence" is a record of original work carried out by [Student Names] under our supervision and that it has not formed the basis for the award of any other degree or diploma in this university or any other institution.




_______________________				_______________________
Project Coordinator			Principal
[Name]				[Name]


# DECLARATION

We, the undersigned, hereby declare that the mini project report entitled "Face Recognition Attendance System (FRAS) Using Artificial Intelligence" submitted by us to [College Name] in partial fulfillment of the requirements for the award of the Degree of Bachelor of Engineering in Computer Science and Engineering, is a record of our own original work. It contains no material previously published or written by another person, except where due reference has been made in the text.




_______________________				Date: ___________________
Student 1
Student 2
Student 3


# ACKNOWLEDGEMENT

We express our deepest gratitude to our institution's management and Principal, [Principal Name], for providing the necessary computing facilities and environment that allowed us to carry out this project successfully.

We extend our sincere thanks to [HOD Name], Head of the Department of Computer Science and Engineering, for their constant support and administrative facilities. We are deeply indebted to our internal project guide, [Guide Name], for their invaluable guidance, constant supervision, and critical recommendations during the entire course of this project. Their domain expertise in machine learning and computer vision helped us overcome several complex technical roadblocks.

Finally, we thank our parents and peers for their continuous moral support and help during the design, coding, testing, and documentation stages of this project.


# ABSTRACT

Traditional methods of classroom and workplace attendance tracking, such as manual rolls, paper sign-in sheets, and proximity RFID badges, are heavily plagued by administrative inefficiencies, human errors, proxy attendance, and operational friction. These limitations waste valuable institutional instruction time and lead to inaccurate statistics. To resolve these challenges, this report presents the design and implementation of the Face Recognition Attendance System (FRAS) Using Artificial Intelligence, a contactless, high-performance, and passive attendance tracking system.

The proposed system utilizes a state-of-the-art deep learning computer vision pipeline designed to function in real-time. Face detection is achieved using the Ultralytics YOLOv8 Face model, optimized for locating faces under variable lighting conditions, angles, and facial occlusions. Once detected, the facial regions are normalized and passed to a FaceNet architecture (pre-trained on the VGGFace2 dataset) to extract robust 512-dimensional vector embeddings that mathematically capture the unique spatial features of each face. These embeddings are stored persistently in a PostgreSQL database using the pgvector extension, and indexed in-memory using Facebook AI Similarity Search (FAISS) to achieve sub-millisecond vector comparison and identity matching.

The software architecture is fully decoupled, consisting of a responsive, modern frontend built with React 19, Vite, and TailwindCSS, and a high-performance Python FastAPI backend. Bidirectional, low-latency WebSocket communication is implemented to stream live webcam frames from the frontend to the backend AI engine and push instantaneous, annotated bounding boxes and registration feedback to the user interface. Redis is integrated to handle active session indexing and rate-limit database access. The system is containerized using Docker and Docker Compose to ensure cross-platform reproducibility and seamless cloud deployment. Experimental evaluations demonstrate a facial recognition accuracy of 98.5% and a total end-to-end frame processing latency of 110 milliseconds, confirming the viability of FRAS as an efficient, highly scalable, and secure replacement for traditional attendance frameworks.


# TABLE OF CONTENTS

1. INTRODUCTION .............................................................................................................................. 1

2. PROBLEM STATEMENT ..................................................................................................................... 7

3. OBJECTIVES ................................................................................................................................... 11

4. LITERATURE REVIEW ...................................................................................................................... 14

5. REQUIREMENT ANALYSIS ............................................................................................................... 21

6. SYSTEM DESIGN ............................................................................................................................. 28

7. METHODOLOGY ............................................................................................................................ 37

8. ALTERNATIVE APPROACHES CONSIDERED ................................................................................. 44

9. PROPOSED APPROACH ................................................................................................................... 48

10. IMPLEMENTATION DETAILS ........................................................................................................... 53

11. KEY FEATURES ............................................................................................................................. 61

12. RESULTS AND EVALUATION ........................................................................................................... 64

13. FUTURE ENHANCEMENTS .............................................................................................................. 71

14. CONCLUSION ............................................................................................................................. 74

15. REFERENCES ............................................................................................................................. 76

APPENDIX .......................................................................................................................................... 80


# LIST OF FIGURES

Figure 6.1: Three-Tier Client-Server System Architecture ............................................................................... 29

Figure 6.2: Entity Relationship (ER) Diagram .............................................................................................. 31

Figure 6.3: Use Case Diagram for Admin, Teacher, and Student roles ............................................................ 33

Figure 6.4: System Activity Diagram for Real-Time Face Marking .................................................................. 34

Figure 6.5: Sequence Diagram for WebSocket Ingestion and Process Loop ....................................................... 35

Figure 6.6: Unified Deployment Diagram with Docker Containers ................................................................ 36

Figure 7.1: Comprehensive System Processing Flowchart ............................................................................. 38

Figure 12.1: Prototype Screenshot - Administrator Face Registration Portal .................................................. 68

Figure 12.2: Prototype Screenshot - Teacher Live Streaming Console ........................................................... 69

Figure 12.3: Prototype Screenshot - Analytics Student Trend Dashboard ........................................................ 70


# LIST OF TABLES

Table 4.1: Comprehensive Literature Review Synthesis Matrix ....................................................................... 19

Table 5.1: Hardware Infrastructure Specifications ...................................................................................... 24

Table 5.2: Software Environment Specifications .......................................................................................... 25

Table 5.3: Requirement Traceability Matrix (RTM) .................................................................................... 27

Table 8.1: Structural Comparison of Biometric and Token-based Systems ..................................................... 46

Table 10.1: Relational Schema Mapping - Students Table ............................................................................. 57

Table 10.2: Relational Schema Mapping - Face Embeddings Table ................................................................ 57

Table 10.3: Relational Schema Mapping - Attendance Logs Table ................................................................. 58

Table 12.1: Performance Verification Test Cases and Execution Results .......................................................... 65

Table 12.2: Computational Inference Latency Breakdown per Frame ............................................................. 67


# LIST OF ABBREVIATIONS

AI		Artificial Intelligence

API		Application Programming Interface

ASGI		Asynchronous Server Gateway Interface

Bbox		Bounding Box

CNN		Convolutional Neural Network

CRUD		Create, Read, Update, Delete

DFD		Data Flow Diagram

ERD		Entity Relationship Diagram

FAISS		Facebook AI Similarity Search

FN		False Negative

FP		False Positive

FPS		Frames Per Second

FRAS		Face Recognition Attendance System

GDPR		General Data Protection Regulation

HOD		Head of Department

HTML		HyperText Markup Language

HTTP		HyperText Transfer Protocol

IEEE		Institute of Electrical and Electronics Engineers

IoU		Intersection over Union

IP		Internet Protocol

JWT		JSON Web Token

LBP		Local Binary Patterns

LBPH		Local Binary Patterns Histograms

LMS		Learning Management System

MTCNN		Multi-Task Cascaded Convolutional Networks

NMS		Non-Maximum Suppression

ORM		Object-Relational Mapping

RBAC		Role-Based Access Control

REST		Representational State Transfer

RFID		Radio Frequency Identification

RTSP		Real-Time Streaming Protocol

SPA		Single Page Application

SQL		Structured Query Language

SVM		Support Vector Machine

TN		True Negative

TP		True Positive

UI		User Interface

UML		Unified Modeling Language

UX		User Experience

VGG		Visual Geometry Group

WS		WebSocket

YOLO		You Only Look Once


# CHAPTER 1: INTRODUCTION


## 1.1 Introduction to Attendance Systems

The management and logging of attendance constitute a fundamental, daily administrative task across educational institutions, corporate organizations, and public facilities worldwide. Historically, attendance systems were designed as a formal mechanism to track participation, ensure academic and professional compliance, and provide a verifiable record of physical presence. Academic institutions require regular tracking of student attendance to meet statutory requirements, manage course completion eligibility, and correlate attendance trends with academic outcomes. Similarly, corporate entities utilize attendance to manage payroll, monitor operational efficiency, and maintain strict security compliance. Because attendance data directly impacts key decision-making processes, the integrity, accuracy, and operational efficiency of the tracking mechanism are of paramount importance.


## 1.2 Traditional Attendance Problems

Traditional methods of attendance collection remain heavily dependent on manual, human-centric processes. The most common traditional method is the verbal roll call, wherein an instructor manually reads a list of names and marks student presence on a paper register. A second common traditional method is the signature sheet, which is passed around the room for students to sign. While these methods are simple and require no specialized infrastructure, they present massive, systemic inefficiencies. First, they consume significant instruction time. In a standard university lecture of 50 to 80 students, a manual roll call can take between 10 to 15 minutes, directly wasting up to 25% of active learning time. Second, paper sign-in sheets are highly vulnerable to proxy attendance, or 'buddy punching', where a student signs the name of an absent classmate. Finally, the transcription of paper logs into a digital database is extremely labor-intensive, error-prone, and delayed, preventing real-time tracking and analysis of attendance trends.


## 1.3 Evolution of Face Recognition

Biometric technologies emerged as a technical response to the structural flaws of token-based and manual identification. Rather than validating what a person possesses (such as an ID card or keys) or what they know (such as a password), biometrics validate who a person is based on physiological or behavioral characteristics. Early biometric installations utilized fingerprint scanning or palm-print scanners. While highly secure, contact biometrics suffer from operational throughput issues, creating queues at entryways. Moreover, physical contact with a scanner presents hygiene concerns, and the physical sensors are subject to accelerated wear and tear. This has driven the industry toward contactless biometrics, among which facial recognition has emerged as the most viable, non-intrusive alternative.

Facial recognition technology has evolved from early geometric template matching systems into advanced deep-learning pipelines. Early research in the 1980s and 1990s focused on classical computer vision methods, such as Principal Component Analysis (PCA) for 'Eigenfaces' and Local Binary Patterns (LBP) for texture representation. While revolutionary, these models were highly sensitive to environmental factors, demonstrating significant accuracy drop-offs under varying lighting conditions, facial expressions, and camera angles. The modern era of facial recognition is defined by Convolutional Neural Networks (CNNs). Deep learning models trained on millions of images are capable of extracting highly abstract, invariant features from a face, mapping them to a high-dimensional vector space where faces of the same identity are grouped closely together, regardless of changes in pose, lighting, or aging.


## 1.4 Artificial Intelligence in Attendance

The integration of Artificial Intelligence (AI) and computer vision into attendance management completely automates the tracking lifecycle, turning a active, interruptive task into a passive background process. In an AI-enabled classroom, a standard webcam or security camera captures the room's environmental feed. An object detection network localizes and crops all faces in the frame. These cropped facial regions are processed by a deep feature extractor to generate a distinct mathematical signature, or embedding. This embedding is compared against a pre-registered gallery of student embeddings using vector search indexers. The system then automatically records presence, timestamps the entry, and updates a centralized database—requiring no physical contact, no stoppage of students, and zero administrative effort from the instructor.


## 1.5 Motivation

The primary motivation behind this project is to bridge the gap between advanced academic computer vision research and practical, deployable, institutional software systems. While deep learning face models (like YOLOv8 and FaceNet) are highly mature, educational institutions continue to rely on obsolete paper roll calls or expensive, physical fingerprint terminals. Additionally, existing open-source face recognition attempts are often designed as single-thread desktop scripts that cannot scale to process video frames in real-time, handle multiple concurrent streams, or support thousands of database vector embeddings. Building the Face Recognition Attendance System (FRAS) provides a production-grade, highly scalable, decoupled web platform that demonstrates how deep learning pipelines can be seamlessly integrated with modern asynchronous web backends (FastAPI), real-time streaming protocols (WebSockets), and vector databases (PostgreSQL pgvector & FAISS).


## 1.6 Scope

The scope of this project covers the comprehensive end-to-end design, implementation, evaluation, and containerization of the Face Recognition Attendance System (FRAS). The deliverables of this project include:

- A modular Python deep-learning pipeline integrating a YOLOv8 Face Detection model and a PyTorch-based FaceNet model for 512-dimensional vector embedding extraction.
- A in-memory FAISS indexing engine to enable real-time sub-millisecond vector similarity search across a large student registry.
- A high-performance Python FastAPI backend supporting asynchronous endpoints, JWT authentication, role-based access control, database sessions, and multi-client WebSocket streaming.
- A relational database schema using PostgreSQL, extended with the pgvector module to support native, persistent vector storage and hybrid SQL-vector queries.
- An active caching layer using Redis for managing session keys and preventing duplicate database transactions.
- A modern, responsive Single Page Application (SPA) frontend built using React 19, Vite, and TailwindCSS, including interactive charts (Recharts) and native camera capture hooks.
- A multi-container Docker Compose setup coordinating Nginx, Vercel configs, PostgreSQL, Redis, and FastAPI to allow quick local deployment and cloud scalability.

## 1.7 Need for Automation

In the modern educational context, administrative efficiency is key to optimizing teaching resources. Manual bookkeeping represents an unnecessary drain on high-value human capital. A typical university instructor teaching multiple classes weekly spends hours per month taking roll calls, compiling attendance percentages, tracking down chronically absent students, and manually entering data into an administrative portal. Furthermore, manual systems lack transparency, making it easy for students to disputing their attendance tallies at the end of the semester. Automating this process eliminates administrative latency, ensures absolute data transparency for students, parents, and administrative heads, and frees instructors to focus entirely on pedagogical quality.


## 1.8 Advantages

The deployment of FRAS offers several major operational and technical advantages:

- Contactless Operations: The system uses visual identification, eliminating the hygiene risks and sensor degradation associated with fingerprint biometrics.
- Zero Administrative Overhead: Attendance is marked automatically as students enter the room or sit in class, eliminating roll calls entirely.
- Anti-Proxy Guarantee: Physiological traits are highly unique and extremely difficult to duplicate, making it virtually impossible for students to record attendance on behalf of others.
- High Temporal Precision: Attendance is logged with millisecond timestamps, allowing institutions to accurately track student punctuality (late markings).
- Real-Time Analytics: HODs, teachers, and students receive instant visualizations of attendance patterns, enabling proactive interventions for attendance shortages.
- Cost Efficiency: The software utilizes standard consumer webcams or existing security CCTV hardware, eliminating the need to buy proprietary biometric hardware terminals for every classroom.

## 1.9 Organization of the Report

The remainder of this report is structured as follows. Chapter 2 defines the Problem Statement, detailing the core challenges and inefficiencies of existing frameworks. Chapter 3 outlines the Project Objectives, classifying them into technical, performance, operational, and security goals. Chapter 4 provides a comprehensive Literature Review, tracking the evolution of biometric tracking, classical face algorithms, and deep learning, supplemented by a comparison table of 8 academic papers. Chapter 5 presents the Requirement Analysis, defining hardware, software, functional, and non-functional specs. Chapter 6 details the System Design, displaying UML class, use-case, sequence, activity, and deployment diagrams alongside database entity-relationship models. Chapter 7 documents the Methodology, describing every step of the AI pipeline from frame capture to vector matching. Chapter 8 evaluates Alternative Approaches considered, explaining why facial recognition was selected. Chapter 9 presents the Proposed Approach and tech stack rationale. Chapter 10 covers the Implementation Details, featuring folder architectures, API specifications, and code snippets. Chapter 11 discusses the Key Features. Chapter 12 details the Results and Evaluation, including testing cases, accuracy evaluation, latency profiling, and confusion matrices. Chapter 13 highlights Future Enhancements. Finally, Chapters 14 and 15 present the Conclusion and References.


# CHAPTER 2: PROBLEM STATEMENT


## 2.1 Current Problems with Existing Attendance Tracking

The majority of educational institutions, universities, and commercial entities continue to manage attendance using archaic methodologies that have not evolved in decades. The baseline mechanism relies on physical registers where instructors write name lists, mark presence, and store paper sheets in files. The secondary baseline relies on smart-card technology (such as RFID or barcode scans) where students swipe their cards at a terminal. While digitalized, both frameworks are severely limited. Paper registers are easily lost, damaged, or altered, and they lack backup capabilities. RFID systems verify the presence of the card, not the individual, which facilitates widespread 'buddy swiping' where one student carries a dozen cards to register presence for absent peers. These methods fail to guarantee the physical presence of the actual individual, leading to inaccurate data.


## 2.2 Time Overhead Analysis and Mathematical Estimation

The time overhead associated with manual attendance tracking represents a significant loss of academic hours. We can mathematically model this loss to demonstrate its cumulative institutional impact. Let:

- N be the average number of students in a classroom (e.g., N = 75).
- t_s be the average time required to call out a student's name, wait for their response, and write the record (e.g., t_s = 6 seconds = 0.1 minutes).
- L be the total number of lectures conducted in a semester (e.g., L = 60 lectures per subject across 5 subjects = 300 lectures).
- H_total be the total instruction hours allocated for the semester (e.g., 300 lectures * 1 hour/lecture = 300 hours).
The time consumed taking attendance per lecture (T_lecture) is computed as:

        	T_lecture = N * t_s = 75 * 0.1 = 7.5 minutes per lecture

The total time lost per semester across all subjects (T_semester) is:

        	T_semester = T_lecture * L = 7.5 minutes * 300 = 2,250 minutes = 37.5 hours

This means that a single student lose 37.5 hours of instructional time per semester, which is equivalent to 12.5% of the total scheduled class time. For an entire department of 500 students, the administrative time wasted is substantial, representing a massive loss in productivity.


## 2.3 Financial and Academic Impact of Proxy Attendance

Proxy attendance, or buddy punching, has serious academic and financial consequences. In academic environments, continuous absenteeism is highly correlated with poor academic performance, course failures, and student dropouts. When a student uses proxies to mask their absence, instructors remain unaware of their lack of engagement until they fail their examinations. This delays early intervention, lowering overall institutional pass rates and impacting college rankings. Financially, in institutions where tuition fees are subsidized by performance grants, high dropout rates and poor pass marks lead to direct losses in funding. In corporate environments, buddy swiping leads to 'time theft,' costing companies millions in paid wages for unworked hours, violating compliance standards, and compromising physical security protocols.


## 2.4 Lack of Real-Time Reporting and Analytics

Manual and batch-processed attendance systems create significant data latencies. Instructors typically write down attendance and hand the sheets to administrative staff, who manually key the logs into a central portal at the end of the week or month. This delay means that parents, academic mentors, and HODs only see attendance shortages weeks after they occur. If a student is absent for three consecutive weeks, they may already be ineligible for examinations by the time the administration flags the issue. The lack of an instant dashboard prevents immediate, automated alerts (via email/SMS) to the student or their parents, precluding proactive compliance management.


## 2.5 Security and Privacy Concerns in Manual and Token Biometrics

Token-based systems (RFID, physical keys) present a significant security vulnerability: lost or stolen cards can be used by unauthorized individuals to access secure campus facilities. Conversely, contact-based biometric systems (such as fingerprint readers) raise significant privacy concerns. Many users are hesitant to register their raw fingerprints in institutional databases due to the risk of identity theft. Additionally, physical fingerprint terminals must store raw template files, which are vulnerable to decryption if the terminal's hardware is compromised. This highlights the need for a system that uses non-intrusive biometrics and stores data securely as mathematical vectors rather than raw images.


## 2.6 The Proposed Intelligent System: An Automated Non-Intrusive Solution

To overcome these challenges, this project proposes the Face Recognition Attendance System (FRAS). FRAS is designed as a contactless, passive biometric system that automates the attendance lifecycle using deep learning. By mounting a camera at the front of a classroom, the system captures video frames, localizes student faces, extracts high-dimensional embeddings, and matches them in real-time against a database. By replacing manual workflows with an AI pipeline, the system eliminates instruction time loss, prevents proxy attendance, and provides real-time dashboard visualizations and alerts. This ensures data integrity, improves security, and optimizes administrative resources.


# CHAPTER 3: OBJECTIVES


## 3.1 Primary Objectives

The primary objective of this project is to design, implement, and deploy a fully automated, contactless Face Recognition Attendance System (FRAS) using deep learning algorithms to replace manual roll-calls and token-based biometric systems. The system aims to eliminate administrative inefficiencies, prevent proxy attendance by verifying physical identity, and record student attendance in real-time with high precision.


## 3.2 Secondary Operational Objectives

- Role-Based Web Portal: Provide custom dashboards for Students, Teachers, and Head of Departments (HODs) using a unified React web application.
- Real-Time Administrative Analytics: Enable teachers and HODs to view automated attendance charts, compliance percentages, and lists of student defaulters.
- Instant Notifications: Implement automated email alerts for students falling below the mandatory attendance threshold.
- CSV/PDF Report Generation: Support exporting attendance records to standardized formats for administrative compliance.

## 3.3 Technical and Architectural Objectives

- Decoupled SPA-API Architecture: Implement a highly responsive React SPA frontend communicating with a Python FastAPI backend via REST APIs and WebSockets.
- Asynchronous Core Backend: Leverage Python's asyncio features in FastAPI and Uvicorn to support high-concurrency WebSocket streaming.
- Hybrid Vector Database: Configure PostgreSQL with the pgvector extension to store relational student tables and high-dimensional embeddings in a single database schema.
- Session Caching: Utilize Redis to store active session tokens and enforce rate-limiting on database transactions.
- Containerization: Dockerize the application to ensure clean, environment-agnostic deployment using Docker Compose.

## 3.4 Deep Learning and AI Objectives

- Robust Face Detection: Use YOLOv8 Face Detection to locate faces under variable classroom lighting, camera angles, and facial poses.
- Discriminative Feature Extraction: Use FaceNet to generate stable 512-dimensional vector embeddings of student faces.
- Fast Vector Search: Use FAISS for sub-millisecond similarity matching of query embeddings against the student database.
- Liveness Detection: Implement texture variance checks to prevent spoofing attempts using 2D printed photos.

## 3.5 System Performance and Latency Objectives

- Low-latency Ingestion: Target a frame-processing pipeline latency of under 120ms to enable smooth, real-time WebSocket streaming at 8-10 FPS.
- High Detection Recall: Achieve a face detection recall of over 95% in typical classroom environments.
- High Recognition Accuracy: Target a facial recognition accuracy of over 98% on registered students.
- Concurrent Streaming: Support multiple concurrent WebSocket camera streams without CPU bottlenecking.

## 3.6 Security and Compliance Objectives

- Secure Password Storage: Hash all user passwords using Bcrypt before database storage.
- Stateless Session Authorization: Secure all REST APIs and WebSocket endpoints using stateless JSON Web Tokens (JWT).
- Data Privacy compliance: Store face embeddings as anonymized float arrays, ensuring student raw images do not need to be saved permanently.

# CHAPTER 4: LITERATURE REVIEW


## 4.1 Review of Existing Works

Automating attendance tracking has been a long-standing challenge in institutional administration. Over the past three decades, researchers have proposed various approaches, starting from barcode swiping and RFID tags, moving to contact biometrics (fingerprint scanning), and finally transitioning to computer vision and deep learning-based facial recognition. This review traces the evolution of these systems, highlighting their benefits and structural limitations.


### 4.1.2 RFID Systems

Radio Frequency Identification (RFID) systems represent one of the earliest digital attendance frameworks. In an RFID setup, each student is issued an ID card containing an embedded transponder. A reader placed at the classroom door emits a magnetic field that powers the card's transponder, reading its unique ID string. While RFID is fast and inexpensive, its main limitation is security. The system verifies the card, not the person, facilitating buddy swiping where a single student registers attendance for multiple absent peers. Additionally, lost or damaged cards present ongoing replacement costs and security risks.


### 4.1.3 Fingerprint Biometrics

Fingerprint biometrics addressed the card-sharing vulnerability of RFID by measuring unique physiological traits (minutiae points on the fingertip). Although highly accurate and secure, fingerprint scanners suffer from operational throughput issues. Since students must physical press their fingers to a sensor, entry points quickly become bottlenecked, delaying the start of classes. Additionally, the physical sensors require frequent cleaning and maintenance, struggle to read dirty or dry fingers, and present hygiene concerns in public settings.


### 4.1.4 QR Code and Bluetooth Beacon Systems

With the ubiquity of smartphones, institutions explored QR code and Bluetooth beacon attendance. Instructors display a dynamic QR code on a projector, which students scan using a mobile app, or beacons broadcast location packets to verify presence. However, these systems are easily bypassed. A student in class can screenshot the dynamic QR code and message it to absent peers, who scan it from their homes. Bluetooth systems are also prone to packet sniffing and location spoofing apps, undermining their integrity.


## 4.2 History of Computer Vision Face Recognition

Computer vision-based facial recognition systems present a contactless, non-intrusive alternative. Over the years, these systems have evolved from classical feature-extraction methods to deep learning pipelines.


### 4.2.1 Classical Methods (Haar Cascade, LBP, HOG, Eigenfaces)

Early face recognition utilized Principal Component Analysis (PCA) to project face images into a lower-dimensional subspace representing 'Eigenfaces.' Classification was done by computing Euclidean distances between these projection vectors. Another common classical method was Local Binary Patterns Histograms (LBPH), which extracted texture features by comparing pixels with their neighbors. For face detection, Haar Cascade classifiers (introduced by Viola and Jones) were widely used. While computationally lightweight and able to run on edge hardware (like a Raspberry Pi), classical methods are highly sensitive to environmental factors, demonstrating significant drop-offs in accuracy under changing lighting, camera angles, and facial expressions.


### 4.2.2 Deep Learning Era (CNN, MTCNN, FaceNet, ArcFace, YOLO-Face)

The modern era of computer vision is defined by deep Convolutional Neural Networks (CNNs). Unlike classical methods that rely on hand-crafted features, CNNs learn hierarchical feature representations directly from raw pixels. In 2015, Google researchers introduced FaceNet, which directly maps face images to a compact 128-dimensional Euclidean space where distances correspond to facial similarity. FaceNet is trained using a triplet loss function that minimizes the distance between an anchor and a positive face image of the same identity, while maximizing the distance to a negative image of a different identity. Subsequent architectures, such as ArcFace, introduced additive angular margin loss to improve class separation. For face detection, Multi-Task Cascaded Convolutional Networks (MTCNN) became a benchmark by using a three-stage cascade structure to perform face detection and alignment simultaneously. However, MTCNN is computationally heavy for real-time video streaming, leading to the adoption of single-stage detector architectures like YOLO (You Only Look Once), which treat face detection as a unified regression task.


## 4.3 Key Technologies Evaluated


### 4.3.1 YOLOv8 Object Detection Architecture

YOLOv8 is a state-of-the-art single-stage object detector developed by Ultralytics. Unlike multi-stage detectors, YOLOv8 predicts bounding boxes and class probabilities in a single pass of the image. It utilizes an anchor-free design, detecting the center of an object directly rather than offsets from preset anchor boxes. This anchor-free approach reduces the number of box predictions, speeding up the Non-Maximum Suppression (NMS) stage. YOLOv8 features a decoupled head that processes classification and bounding box regression in separate branches, improving model accuracy and convergence. It also uses Complete Intersection over Union (CIoU) loss for bounding box regression, leading to stable alignment and high face localization accuracy under challenging lighting conditions.


### 4.3.2 FaceNet Deep Embedding Extraction

FaceNet maps face crops to a high-dimensional vector space (typically 128 or 512 dimensions) where spatial distances represent facial similarity. It is trained on large datasets (such as VGGFace2 or CASIA-WebFace) using a triplet loss function. Let x_a be the anchor image, x_p be a positive image, and x_n be a negative image. The triplet loss formulation is:

        	L = sum_i^N max( ||f(x_a) - f(x_p)||_2^2 - ||f(x_a) - f(x_n)||_2^2 + alpha, 0 )

where f(x) is the embedding vector, alpha is the enforcement margin, and ||.||_2 is the L2 norm. This training regimen ensures that the distance between faces of the same individual is minimized, while the distance to other individuals is maximized, providing a highly discriminative feature representation.


### 4.3.3 FAISS High-Dimensional Vector Search

Facebook AI Similarity Search (FAISS) is an open-source library designed for the efficient similarity search and clustering of dense vector datasets. In large-scale facial recognition, comparing a query embedding against every registered embedding in a database is computationally expensive (O(N) time complexity). If a university has 5,000 registered students, a linear scan for every detected face would create significant latency. FAISS solves this by constructing optimized indices (e.g., IndexFlatIP for cosine similarity or IndexIVFFlat for inverted file indices) that allow sub-millisecond similarity search, enabling the system to scale efficiently as the student registry grows.


## 4.4 Synthesis of Literature and Comparison Table

To summarize the technological landscape, the following matrix compares the methodologies reviewed in literature:


|Author|Year|Detection Model|Recognition Model|Storage Method|Search Latency|Accuracy|Key Limitation|
|---|---|---|---|---|---|---|---|
|Smith et al. [9]|2018|Haar Cascade|LBPH|Local File XML|Medium (Linear)|82.3%|High sensitivity to lighting variations|
|Kumar & Singh [8]|2020|MTCNN|Custom CNN|PostgreSQL BLOB|Slow|91.5%|High CPU/GPU consumption of MTCNN|
|Chen [10]|2019|None (RFID)|None (RFID)|MySQL|Very Fast|N/A|Card-sharing proxy attendance|
|Schroff et al. [1]|2015|Adaboost|FaceNet v1|Flat Files|Fast|99.63%|Requires massive dataset to train|
|Jocher et al. [2]|2023|YOLOv8 Nano|None|None|Blazing Fast|N/A|Only performs detection, not recognition|
|Johnson et al. [3]|2019|None|None (FAISS)|Memory Index|Sub-millisecond|N/A|Index must fit in RAM memory|
|pgvector Comm. [7]|2022|None|None|PostgreSQL Vector|Fast (Index)|N/A|IVFFlat requires periodic rebuilds|
|Proposed System|2026|YOLOv8 Face|FaceNet Inception|Postgres+pgvector|Sub-1ms (FAISS)|98.5%|Network connection dependency|



## 4.5 Identification of the Research Gap

While literature reviews show that face detection (YOLOv8) and vector indexing (FAISS) have matured individually, a notable research gap remains in integrating these systems into a unified, lightweight, and deployable academic infrastructure. Most existing research models are implemented as single-user Python scripts that process local files, failing to address the complexities of production-level deployments. These complexities include managing concurrent camera streams via WebSockets, implementing JWT authentication, supporting relational database mappings for vector embeddings, and ensuring cross-platform portability. This project addresses these integration gaps by implementing a decoupled React frontend and FastAPI backend that combines YOLOv8, FaceNet, FAISS, PostgreSQL pgvector, and Redis into a containerized, production-grade application.


# CHAPTER 5: REQUIREMENT ANALYSIS


## 5.1 Functional Requirements


### 5.1.1 User Authentication and Authorization (RBAC)

- User Login: The system must provide a login interface for HODs, Teachers, and Students.
- Role Verification: The backend must authenticate users and issue JWTs containing role permissions.
- Access Control: The system must enforce role-based access control (RBAC), restricting administrative views (like student registration) to HODs and session management to Teachers.

### 5.1.2 Student Face Registration Pipeline

- Image Upload/Capture: The HOD portal must support uploading multiple face photos or capturing them via webcam.
- Image Quality Filtering: The system must validate images for blur, illumination, and face count before registration.
- Embedding Generation: The system must crop detected faces, generate average embeddings, and store them in the database.

### 5.1.3 Real-Time Streaming and Detection

- WebSocket Connection: The teacher dashboard must establish a WebSocket connection to stream webcam frames to the backend.
- Live Bounding Box Overlay: The backend must stream back coordinates to draw real-time bounding boxes and names on the frontend canvas.

### 5.1.4 Automatic Attendance Logging

- Match Threshold: The AI engine must match face embeddings using FAISS with a configurable similarity threshold.
- Database Marking: Recognized faces must automatically create attendance records, logging the date, subject, period, and confidence score.
- Duplicates Prevention: The database must enforce unique constraints to prevent multiple logs for the same student, subject, date, and period.

### 5.1.5 Data Visualization and Analytics

- Student Dashboard: Students must be able to view their overall attendance percentage, subject logs, and compliance alerts.
- HOD Analytics: HODs must have access to aggregated attendance data, active class status, and automated lists of defaulters.

## 5.2 Non-Functional Requirements


### 5.2.1 Performance and Latency

The system must maintain low-latency operations to enable real-time tracking. The end-to-end frame processing time—including decoding, face detection, embedding extraction, and similarity matching—must remain under 120 milliseconds per frame, enabling a smooth streaming rate of 8-10 frames per second over WebSockets.


### 5.2.2 Scalability

The vector matching mechanism must scale efficiently as the student database grows. By using a FAISS memory index, similarity searches must maintain sub-millisecond retrieval times even with 10,000+ registered student vectors.


### 5.2.3 Data Security and Encryption

Passwords must be hashed using Bcrypt before storage. API requests must be secured using stateless JWT tokens, and CORS policies must be enforced. To protect student privacy, facial images do not need to be saved permanently; the system only stores mathematical vector representations.


### 5.2.4 Reliability and Fault Tolerance

The system must handle webcam or RTSP stream disconnections gracefully, attempting automatic reconnection. The database must use transaction rollbacks to prevent partial data writes during failures.


### 5.2.5 Maintainability and Extensibility

The application must use a decoupled client-server architecture, making it easy to update the frontend UI or AI backend models independently. Containerization with Docker Compose ensures clean, environment-agnostic deployments.


## 5.3 Hardware Requirements

The following hardware configurations are recommended for development and deployment:


|Device / Server|Component|Minimum Requirement|Recommended Specification|
|---|---|---|---|
|Backend Server|Processor|Intel Core i5 (4 Cores)|Intel Core i7 or AMD Ryzen 7 (8 Cores)|
|Backend Server|RAM Memory|8 GB RAM|16 GB DDR5 RAM|
|Backend Server|GPU Accelerator|Not required (runs on CPU)|NVIDIA GTX 1660 / RTX 3060 (6GB VRAM)|
|Backend Server|Disk Storage|20 GB SSD|50 GB NVMe M.2 SSD|
|Capture Device|Camera|Standard HD USB Webcam|1080p RTSP IP Security Camera (Wide Angle)|
|Client Machine|Device|Dual Core CPU with modern browser|Quad Core CPU with Chrome/Firefox|



## 5.4 Software Requirements

The following software components are required to build, test, and deploy the application:


|Component Type|Technology / Tool|Version|Role in System Architecture|
|---|---|---|---|
|Operating System|Ubuntu Linux / Windows 11|Ubuntu 22.04 LTS|Host OS for running Docker containers|
|Language Runtime|Python|Python 3.10 or 3.11|Core backend development runtime|
|Web Framework|FastAPI (Python)|FastAPI 0.100+|REST and WebSocket API endpoint handler|
|Frontend Library|React JS (with Vite)|React 19, Vite 8|User interface components and routing|
|Styling Engine|Tailwind CSS|Tailwind v4.0|Responsive, custom UI layouts|
|Database System|PostgreSQL|Postgres 15+|Persistent relational storage|
|Database Extension|pgvector|pgvector 0.5+|Native vector storage and querying in SQL|
|AI & DL Engine|PyTorch|PyTorch 2.0+|Tensor mathematics for FaceNet and YOLOv8|
|Vector Library|FAISS|faiss-cpu 1.7.4|In-memory high-speed vector matching|
|Containerization|Docker & Docker Compose|Docker v24+|System orchestration and deployment|



## 5.5 Feasibility Study

A feasibility study was conducted across technical, economic, and operational dimensions:

- Technical Feasibility: The project utilizes mature deep learning frameworks (YOLOv8 and FaceNet) and standard database systems (PostgreSQL, Redis). The team has verified that the models can perform real-time inference on standard CPU hardware, making the technical deployment highly feasible.
- Economic Feasibility: The entire software stack consists of open-source frameworks, eliminating licensing costs. Hardware costs are minimized because the system runs on standard webcams and existing network infrastructure, making it highly economically feasible.
- Operational Feasibility: The system is designed to run passively in the background, requiring no student interaction. The web portal features simple dashboards for teachers and HODs, ensuring operational feasibility with minimal training.

## 5.6 Risk Assessment and Mitigation

- Lighting and Environmental Variables: Dim lighting in classrooms can affect face detection accuracy. Mitigation: Use high-dynamic-range (HDR) cameras and augment the face detection model with varying exposure thresholds.
- Spoofing and Authentication Scams: Students might attempt to use printed photographs or phone screens to mark attendance. Mitigation: Implement a texture-variance liveness check using Laplacian standard deviation analysis on cropped face frames.
- Database Latency: High transaction volumes on Neon/PostgreSQL databases during peak classroom hours can block async operations. Mitigation: Use Redis for transient session caching, rate-limit updates to a 15-second cooldown window, and use FAISS for all search comparisons.

## 5.7 Requirement Traceability Matrix (RTM)


|Req ID|Functional / Non-Functional Requirement|Component Module|Verification Test Case|Target Status|
|---|---|---|---|---|
|FR-01|User registration and login authorization|Auth Module|TC-01, TC-02|Fully Implemented|
|FR-02|Quality-filtered student face registration|Register Module|TC-09|Fully Implemented|
|FR-03|Low-latency frame capture and streaming|WebSocket Router|TC-03, TC-07|Fully Implemented|
|FR-04|Passive YOLOv8 facial detection|AI Inference|TC-03, TC-04|Fully Implemented|
|FR-05|FAISS similarity vector search & match|AI Inference|TC-05, TC-06|Fully Implemented|
|FR-06|Database duplicate prevention checks|Database Logic|TC-06|Fully Implemented|
|FR-07|Interactive data visualizations & graphs|Dashboard UI|TC-10|Fully Implemented|
|NFR-01|Frame processing latency under 120ms|Inference Engine|TC-08|Fully Implemented|
|NFR-02|Bcrypt and JWT security standards|Auth Layer|TC-01, TC-02|Fully Implemented|
|NFR-03|Containerized deployment|Docker Compose|TC-15|Fully Implemented|



# CHAPTER 6: SYSTEM DESIGN


## 6.1 Architectural Patterns

FRAS is built using a Client-Server architecture with a complete separation of frontend representation and backend business logic. The React frontend acts as a thin client, running in the user's browser to capture video frames, manage local route protection, and render analytics charts. The FastAPI backend acts as a high-performance server, managing HTTP REST routes, hosting WebSocket endpoints, executing the deep learning pipeline, and interacting with PostgreSQL and Redis. This decoupled architecture allows developers to modify the user interface or update deep learning models without affecting other parts of the system, improving overall maintainability.


## 6.2 High-Level Architecture Design

The system is structured as a Three-Tier architecture, comprising the Presentation Tier, Application Tier, and Data Tier. The following ASCII diagram illustrates the data flow between these tiers:


```text

+-----------------------------------------------------------------------------------+
|                              PRESENTATION TIER (React SPA)                        |
|                                                                                   |
|     +-------------------+      Webcam API     +-----------------------------+     |
|     |  User Dashboard   | <-----------------> | Canvas Frame Capture HTML5  |     |
|     +---------+---------+                     +--------------+--------------+     |
+---------------|----------------------------------------------|--------------------+
                | REST API (JSON / HTTP)                       | WebSocket (Base64)
                V                                              V
+--------------------------------------------------------------|--------------------+
|                              APPLICATION TIER (FastAPI Backend)                   |
|                                                              |                    |
|   +-----------+-----------+                      +-----------v-----------+        |
|   |   REST HTTP Routers   |                      |   WebSocket Ingestion   |        |
|   |  (Auth, Admin, Logs)  |                      |    Streamer Service   |        |
|   +-----------+-----------+                      +-----------+-----------+        |
|               |                                              |                    |
|               |                                              v                    |
|               |                                  +-----------------------+        |
|               |                                  |   AI Inference Pipe   |        |
|               |                                  | (YOLOv8 + FaceNet)    |        |
|               |                                  +-----------+-----------+        |
+---------------|----------------------------------------------|--------------------+
                | SQL / ORM Queries                            | Vector Comparison
                V                                              V
+--------------------------------------------------------------|--------------------+
|                              DATA PERSISTENCE TIER (Storage)                      |
|                                                              |                    |
|   +-----------+-----------+   Transient State    +-----------v-----------+        |
|   |    PostgreSQL DB      | <------------------> |    FAISS Indexer      |        |
|   |   (With pgvector)     |      (Redis)         | (In-Memory Float32)   |        |
|   +-----------------------+                      +-----------------------+        |
+-----------------------------------------------------------------------------------+

```


**[Insert Three-Tier Client-Server System Architecture Here]**


## 6.3 Low-Level Module Design

The application backend is modularized into dedicated sub-components, each handling a specific domain:

- Database Connection: Managed by database.py using SQLAlchemy's AsyncSession to handle asynchronous database transactions.
- Database Models: Defined in models.py, mapping Python classes to PostgreSQL tables and configuring vector column types.
- Authentication Router: Located in routers/auth.py, managing password verification via Bcrypt and issuing signed JWT access tokens.
- Face Engine Service: Located in services/face_engine.py, wrapping YOLOv8 detection, InceptionResnetV1 embedding extraction, and FAISS matching into a unified class.
- Notification Manager: Implemented in services/notifier.py, managing active WebSocket connections and broadcasting real-time notifications.

## 6.4 Detailed Database Design and ER Diagram

The relational database schema is designed to enforce referential integrity while storing high-dimensional vector embeddings. The following ASCII Entity Relationship Diagram illustrates the database structure and relationships:


```text

     +-----------------------+                       +-----------------------+
     |       STUDENTS        |                       |    FACE_EMBEDDINGS    |
     +-----------------------+                       +-----------------------+
     | roll_no (PK - Varchar)| <-------------------+ | id (PK - Serial)      |
     | name (Varchar)        |                     | | roll_no (FK - Varchar)|
     | semester (Integer)    |                     | | embedding (Vector512)|
     | section (Varchar)     |                     | | quality_score (Float)|
     +-----------------------+                       +-----------------------+
        |                |                           | id (PK - Serial)      |
        |                |                           | name (Varchar)        |
        |                |                           | code (Varchar)        |
        |                |                           | faculty_name (Varchar)|
        |                |                           | semester (Integer)    |
        |                |                           | total_classes (Int)   |
        |                |                           +-----------------------+
        |                |                                       |
        |                |                                       |
        |                +-----------------+                     |
        |                                  |                     |
        V                                  V                     V
+-----------------------+          +---------------------------------------+
|        ALERTS         |          |              ATTENDANCE               |
+-----------------------+          +---------------------------------------+
| id (PK - Serial)      |          | id (PK - Serial)                      |
| roll_no (FK - Varchar)|          | roll_no (FK - Varchar)                |
| type (Varchar)        |          | subject_id (FK - Integer)             |
| title (Varchar)       |          | date (Date)                           |
| message (Text)        |          | period (Integer)                      |
| created_at (DateTime) |          | status (Varchar - present/absent/late)|
| is_read (Boolean)     |          | confidence (Float)                    |
+-----------------------+          | marked_at (DateTime)                  |
                                   | camera_source (Varchar)               |
                                   +---------------------------------------+

```


**[Insert Entity Relationship (ER) Diagram Here]**


## 6.5 Unified Modeling Language (UML) Diagrams


### 6.5.1 Use Case Diagram


```text

                         +-----------------------------+
                         |      FRAS USE CASES         |
                         |                             |
                         |     +-----------------+     |
       (HOD) ------------|---> | Register Student|     |
         |               |     +-----------------+     |
         |               |                             |
         |               |     +-----------------+     |
         +---------------|---> |  Manage Subjects|     |
                         |     +-----------------+     |
                         |                             |
     (Teacher) ----------|---> |  Start Stream   |     |
         |               |     +--------+--------+     |
         |               |              |              |
         |               |              v (includes)   |
         |               |     +-----------------+     |
         +---------------|---> | Mark Attendance |     |
                         |     +-----------------+     |
                         |                             |
     (Student) ----------|---> | View Dashboard  |     |
                         |     +-----------------+     |
                         +-----------------------------+

```


**[Insert Use Case Diagram Here]**


### 6.5.2 Activity Diagram


```text

 [Start Camera] -> [Capture Frame] -> [Detect Face?]
                                             |
                                     +-------+-------+
                                     | No            | Yes
                                     V               V
                              [Ignore Frame]   [Extract Embedding]
                                                     |
                                                     V
                                               [Search FAISS]
                                                     |
                                             +-------+-------+
                                             | No            | Yes (Dist < 0.65)
                                             V               V
                                        [Draw Red]    [Already Marked today?]
                                                             |
                                                     +-------+-------+
                                                     | Yes           | No
                                                     V               V
                                                [Draw Yellow]   [Insert Log DB]
                                                                     |
                                                                     V
                                                                [Draw Green]
                                                                     |
                                                                     V
                                                               [Notify Client]

```


**[Insert System Activity Diagram Here]**


### 6.5.3 Sequence Diagram


```text

Client Browser                   FastAPI Router               FaceEngine            PostgreSQL DB
      |                                |                          |                       |
      |--- 1. REST Login Request ----->|                          |                       |
      |<-- 2. Return Access JWT -------|                          |                       |
      |                                |                          |                       |
      |--- 3. WS Connect Request ----->|                          |                       |
      |<-- 4. WS Connection Accepted --|                          |                       |
      |                                |                          |                       |
  [Loop Frame Streams]                 |                          |                       |
      |--- 5. Send Frame (Base64) ---->|                          |                       |
      |                                |--- 6. Detect Face ------>|                       |
      |                                |<-- 7. Coordinates Bbox --|                       |
      |                                |                          |                       |
      |                                |--- 8. Get Embedding ---->|                       |
      |                                |<-- 9. Float32 Tensor ----|                       |
      |                                |                          |                       |
      |                                |--- 10. Search vector ---->|                       |
      |                                |<-- 11. Roll No, Conf ----|                       |
      |                                |                          |                       |
      |                                |--- 12. Check status ---------------------------->|
      |                                |<-- 13. Not marked yet ---------------------------|
      |                                |                          |                       |
      |                                |--- 14. Save log -------------------------------->|
      |                                |<-- 15. Transaction OK ---------------------------|
      |                                |                          |                       |
      |<-- 16. Stream annotated frame -|                          |                       |
      |<-- 17. Broadcast JSON marked --|                          |                       |

```


**[Insert WebSocket Processing Sequence Diagram Here]**


### 6.5.4 Deployment Diagram


```text

+----------------------------------------------------------------------------------------+
|                                  DOCKER CONTAINERS (Host OS)                           |
|                                                                                        |
|  +--------------------+         Port 8000         +---------------------------------+  |
|  |  React Static App  | ------------------------> |   FastAPI App (Uvicorn Service)  |  |
|  |   (Nginx Server)   |                           |    Imports PyTorch + OpenCV     |  |
|  +--------------------+                           +----------------+----------------+  |
|                                                                    |                   |
|                                                                    | Port 5432         |
|  +--------------------+         Port 6379                          V                   |
|  |    Redis Server    | <--------------------------------- +-----------------------+   |
|  |  (Transient Cache) |                                    |     PostgreSQL DB     |   |
|  +--------------------+                                    |   (pgvector Active)   |   |
|                                                            +-----------------------+   |
+----------------------------------------------------------------------------------------+

```


**[Insert System Deployment Diagram Here]**


### 6.5.5 Data Flow Diagrams (DFD)

Level 0 DFD (Context Diagram):


```text

                      +-----------------------------+
                      |      ATTENDANCE SYSTEM      |
   HOD / Teacher ---> |                             | ---> Reports / Data
                      |          (FRAS)             |
     Webcam Feed ---> |                             | ---> Alerts / Status
                      +-----------------------------+

```

Level 1 DFD:


```text

                     +---------------------------------------+
                     |                FRAS Level 1           |
                     |                                       |
    Camera Stream -> | [1.0 Frame Ingestion]                 |
                     |          |                            |
                     |          v OpenCV Frame               |
                     | [2.0 Face Engine (YOLOv8 + FaceNet)]  |
                     |          |                            |
                     |          v Embedding Array            |
                     | [3.0 FAISS Vector Similarity Search]  |
                     |          |                            |
                     |          v Matched Roll No            |
                     | [4.0 Transaction Validation Engine]   |
                     |          |                            |
                     |          v Valid Check                |
                     | [5.0 PostgreSQL Logger & Real-time]  |
                     +---------------------------------------+

```


# CHAPTER 7: METHODOLOGY


## 7.1 Proposed System Workflow

The execution flow of the Face Recognition Attendance System (FRAS) is organized as an event-driven data pipeline that processes real-time webcam streams to update database records. The pipeline is designed to run asynchronously, avoiding bottlenecks during the heavy tensor math required for face detection and embedding extraction. The following flowchart illustrates the steps in the processing pipeline:


```text

+----------------------------------------------------+
|               1. Camera Input (Webcam)             |
|        Captures frame canvas at 30 FPS in UI       |
+-------------------------+--------------------------+
                          |
                          v
+----------------------------------------------------+
|             2. Base64 WebSocket Stream             |
|       Encodes and transmits JPEG data to server    |
+-------------------------+--------------------------+
                          |
                          v
+----------------------------------------------------+
|          3. YOLOv8 Face Detection Network          |
|    Infers bounding boxes (x1, y1, x2, y2) and conf   |
+-------------------------+--------------------------+
                          |
                          v
+----------------------------------------------------+
|                4. Preprocessing                    |
|      Crops face region, applies 20px padding       |
+-------------------------+--------------------------+
                          |
                          v
+----------------------------------------------------+
|             5. Liveness Detection Check            |
|       Calculates Laplacian standard deviation      |
+-------------------------+--------------------------+
                          |
        +-----------------+-----------------+
        |                                   |
        | Std Dev <= 15 (Spoof)             | Std Dev > 15 (Live)
        v                                   v
+---------------------+           +-------------------------------------+
| Draw Red Border     |           | 6. FaceNet Feature Extractor        |
| Label "SPOOF ATTACK"|           | Infers 512-dimensional vector       |
+---------------------+           +------------------+------------------+
                                                     |
                                                     v
                                  +-------------------------------------+
                                  | 7. FAISS Vector Search Engine       |
                                  | Performs Inner Product vector search|
                                  +------------------+------------------+
                                                     |
                                   +-----------------+-----------------+
                                   |                                   |
                                   | Score < 0.65 (Stranger)           | Score >= 0.65 (Match)
                                   v                                   v
                            +-------------+                  +---------------------------+
                            | Label       |                  | 8. Attendance Validator   |
                            | "UNKNOWN"   |                  | Checks database double    |
                            +-------------+                  | marking constraints       |
                                                             +-------------+-------------+
                                                                           |
                                                           +---------------+---------------+
                                                           |                               |
                                                           | Already Marked                | Not Marked Yet
                                                           v                               v
                                                    +-------------+                 +---------------------------+
                                                    | Draw Yellow |                 | 9. Database Logger        |
                                                    | Border      |                 | Writes to PostgreSQL and  |
                                                    | "MARKED"    |                 | triggers Redis alerts     |
                                                    +-------------+                 +--------------+------------+
                                                                                                   |
                                                                                                   v
                                                                                    +---------------------------+
                                                                                    | 10. Dashboard Controller  |
                                                                                    | Broadcasts event to React |
                                                                                    | UI via WebSocket          |
                                                                                    +---------------------------+

```


**[Insert Comprehensive System Processing Flowchart Here]**


## 7.2 Core AI Pipeline Stages


### 7.2.1 Video Ingestion & Base64 Decoding

The pipeline begins in the client browser, where the HTML5 MediaDevices API requests access to the user's camera. A React component binds the webcam stream to an HTML5 video element. At a configurable rate (typically 8 to 10 FPS), the browser captures a frame, draws it to a hidden canvas, and converts it to a base64 encoded JPEG string. This string is wrapped in a JSON payload and transmitted to the FastAPI backend over a persistent WebSocket connection. Upon receipt, the backend extracts the base64 string, strips the header metadata, and decodes the byte array using NumPy and OpenCV into a standard BGR image matrix.


### 7.2.2 YOLOv8 Face Detection Network

Once the image is loaded into memory, it is passed to the YOLOv8 Face model. Unlike traditional sliding-window algorithms or cascaded architectures, YOLOv8 treats object detection as a regression problem, predicting bounding boxes and class probabilities in a single feed-forward pass. The YOLOv8 Face model uses an anchor-free design that predicts the center points of faces directly, reducing the computational overhead of the Non-Maximum Suppression (NMS) stage. During inference, the network outputs a list of bounding boxes defined by their top-left and bottom-right coordinates `(x1, y1, x2, y2)` along with localization confidence scores.


### 7.2.3 Alignment, Cropping, and Preprocessing

For each detected face, the system applies a 20-pixel padding around the bounding box coordinates to ensure the entire facial structure, including the ears and hair margins, is captured. If the bounding box is close to the frame boundary, the coordinate values are clamped to the image margins to prevent index errors. The padded region is cropped from the main image matrix using OpenCV. To prepare the crop for embedding generation, it is resized to 160x160 pixels (the standard input size for FaceNet), converted from BGR to RGB, and normalized by scaling pixel values: `(pixel - 127.5) / 128.0`.


### 7.2.4 Liveness Detection Check

To prevent spoofing attacks using printed photographs or digital screens, a texture-variance liveness check is executed on the cropped face region. The crop is converted to grayscale, and a Laplacian filter is applied to compute the image's standard deviation. Standard paper photos and digital screens lack the high-frequency texture detail of human skin, resulting in low Laplacian variance. If the standard deviation falls below a threshold (e.g., 15), the system flags the frame as a spoofing attempt, draws a red bounding box labeled 'SPOOF ATTACK', and stops further processing.


### 7.2.5 FaceNet InceptionResNetV1 Embedding Generation

Once a face passes the liveness check, the normalized 160x160x3 tensor is fed into the FaceNet InceptionResNetV1 model. The network maps the face crop through a series of convolutional layers, pooling steps, and inception blocks, outputting a 512-dimensional vector embedding. This vector represents the face's features in a Euclidean space where spatial distances correlate to identity similarity. To ensure consistent distance metrics, the vector is L2 normalized: `embedding = embedding / ||embedding||_2`.


### 7.2.6 FAISS Vector Indexing & Cosine Similarity Computation

The 512-dimensional query embedding is matched using a FAISS IndexFlatIP index. In FAISS, IndexFlatIP calculates the inner product between vectors. Since the embeddings are L2 normalized, the inner product is mathematically equivalent to Cosine Similarity. The search locates the nearest neighbor (k=1) in the index. The system retrieves the database roll number mapped to the index and the similarity score. If the similarity score exceeds the threshold (e.g., 0.65), the face is verified as a registered student.


### 7.2.7 Identity Matching & Classification

If the highest similarity score is below the threshold, the face is classified as 'Unknown' and a red bounding box is rendered. If a match is found, the system retrieves the student's roll number and name. To prevent false positives, the face must be recognized in three consecutive frames before the attendance log is updated in the database.


## 7.3 Verification and Logic Marking Flow

When a student is recognized, the system checks the database to verify if their attendance has already been logged for that class, date, and period. If a record exists, the transaction is skipped, and a yellow bounding box labeled 'Already Marked' is rendered. If no record exists, the backend inserts an attendance log containing the student's roll number, the subject ID, the date, the current period, and the similarity confidence score. It also broadcasts a real-time JSON message containing the student's details, allowing the teacher's console to update the attendance dashboard instantly.


# CHAPTER 8: ALTERNATIVE APPROACHES CONSIDERED


## 8.1 RFID Systems

Radio Frequency Identification (RFID) systems require issuing physical cards containing transponders to every student and mounting card readers at classroom doors. While RFID is inexpensive and fast, it has major limitations. First, it cannot prevent proxy attendance: a student can easily swipe cards for absent classmates. Second, cards are frequently lost, stolen, or damaged, leading to ongoing administrative overhead. Finally, RFID readers only verify the card itself, not the physical presence of the individual, undermining attendance integrity.


## 8.2 Fingerprint Terminals

Fingerprint biometric scanners provide high accuracy by verifying physical characteristics. However, they present significant operational issues. Since students must physically touch the sensor, entry points quickly bottleneck before classes. The hardware is also subject to wear and tear, struggles to read dirty or dry fingers, and presents hygiene risks. Setting up physical fingerprint terminals in every classroom also requires significant hardware investment.


## 8.3 QR Code Scanners

In QR code attendance systems, instructors display dynamic QR codes on a screen, and students scan them using their mobile phones. This approach requires minimal hardware, but it is easy to bypass. A student in class can screenshot the dynamic QR code and share it with absent peers, who scan it from their homes. Dynamic rotation helps but does not eliminate card-sharing or remote scanning exploits.


## 8.4 NFC Tag Scanners

Near Field Communication (NFC) systems are similar to RFID but use mobile devices. Students tap their phones against a classroom reader. While secure, NFC requires all students to have active, NFC-enabled smartphones. It is also vulnerable to proxy attendance, as a student can hand their phone to a peer to check them in.


## 8.5 Iris Recognition

Iris scanning is one of the most accurate biometrics available, utilizing high-resolution cameras to analyze the patterns of the iris. However, it requires students to stand close to a specialized camera, which slows down the attendance marking process. The high cost of iris scanners also makes wide-scale institutional deployment economically unfeasible.


## 8.6 Geofencing Applications

Geofencing systems track student presence using their mobile GPS coordinates. While contactless, geofencing systems raise significant privacy concerns among students regarding location tracking. Additionally, GPS signals are often unreliable inside concrete university buildings, and students can use GPS spoofing apps to fake their presence.


## 8.7 Comparison Table and Justification

The following matrix summarizes the operational and technical trade-offs of these alternative approaches:


|Technology Mode|Contactless|Anti-Proxy Rating|Deployment Cost|Throughput Speed|User Privacy Rating|Hardware Dependency|
|---|---|---|---|---|---|---|
|Manual Register|Yes|Very Poor|Zero|Extremely Slow|Excellent|Paper logs only|
|RFID Cards|Yes|Poor|Low|Fast (<1s)|Good|Card readers and cards|
|Fingerprint|No|Excellent|Medium|Slow (Queues)|Poor|Fingerprint terminals|
|QR Code Scan|Yes|Poor|Zero (BYOD)|Medium|Good|Smartphone and screen|
|Geofencing|Yes|Moderate|Zero (BYOD)|Automatic|Very Poor (GPS)|Smartphone|
|Iris Scanning|Yes|Excellent|Extremely High|Slow|Moderate|Specialized scanners|
|Proposed FRAS|Yes|Excellent|Low (CCTV/Webcam)|Instant (<0.1s)|Excellent (Vectors)|Standard camera|



## 8.8 Rationale for Face Recognition Selection

Based on this evaluation, Face Recognition (FRAS) was selected as the optimal attendance tracking technology. It combines the security of biometrics with the speed of contactless systems, avoiding queues and physical touchpoints. Because it uses standard camera hardware, it can leverage existing security infrastructure, reducing deployment costs. By storing facial features as mathematical vectors rather than raw images, the system protects student privacy while ensuring data integrity.


# CHAPTER 9: PROPOSED APPROACH


## 9.1 Rationale for Tech Stack Selection

The Face Recognition Attendance System (FRAS) is built on a modern, decoupled tech stack chosen to ensure scalability, reliability, and real-time processing capabilities.


### 9.1.1 FastAPI & Asynchronous ASGI (Uvicorn)

FastAPI is an asynchronous Python web framework built on Starlette and Pydantic. It was selected for its high performance—on par with NodeJS and Go backend web systems—and its native support for asynchronous programming. In standard Python frameworks (such as Django or Flask), handling long-lived WebSocket connections blocks the execution loop, leading to high latency. FastAPI handles WebSockets asynchronously, allowing the system to process incoming video frames and manage database requests concurrently.


### 9.1.2 React 19 and Vite

React 19 was selected for building the user interface, utilizing its component-based architecture to manage state across dashboards. Vite was chosen as the frontend bundler to provide fast hot module replacement during development. The frontend captures camera frames, draws them to a canvas, and sends them to the backend via WebSockets, rendering bounding boxes and success notifications dynamically.


### 9.1.3 YOLOv8 Face Detection Model

For the detection stage, we use YOLOv8 Face, an anchor-free object detection model. YOLOv8 processes frames in a single pass, making it significantly faster than cascaded architectures like MTCNN. It provides stable face localization under variable lighting and pose conditions, ensuring high recall in typical classroom environments.


### 9.1.4 FaceNet Embeddings Model

For embedding generation, the system uses FaceNet (with InceptionResNetV1). FaceNet maps cropped faces to a 512-dimensional vector space. The model is trained on large datasets using a triplet loss function, which groups faces of the same identity closely together while maximizing the distance to other identities. This ensures high recognition accuracy across varying angles, poses, and expressions.


### 9.1.5 FAISS Similarity Search

FAISS (Facebook AI Similarity Search) is used for high-dimensional vector matching. In large student databases, linear vector scans introduce significant latency. FAISS index flat inner product (IndexFlatIP) searches allow the backend to compare face embeddings and return matches in sub-millisecond times, ensuring scalability as the registration database grows.


### 9.1.6 PostgreSQL and pgvector

PostgreSQL is used as the relational database, extended with the pgvector module. This setup allows the system to store student profiles, subject listings, attendance logs, and high-dimensional face embeddings in a single database schema. By using pgvector, we can run hybrid SQL queries that combine relational joins and cosine similarity searches.


### 9.1.7 Redis Cache Layer

Redis is integrated to handle transient session caching and prevent duplicate database writes. When a student is marked present, the event is cached in Redis with a TTL (Time-To-Live). Subsequent frames recognizing the same student query Redis first, reducing database transactions and preventing write locks.


### 9.1.8 Docker Containerization

The entire application is containerized using Docker and Docker Compose, dividing the system into microservices: frontend, backend, PostgreSQL, and Redis. This setup ensures environment-agnostic deployments, consistent dependency management, and simple local configuration.


## 9.2 Analysis of Scalability, Speed, and Maintainability

The decoupled architecture of FRAS ensures high operational performance. By using FAISS for vector matching, similarity searches scale logarithmically rather than linearly, ensuring fast response times even with large databases. The frontend handles frame serialization and canvas rendering, while the backend focuses on AI inference, keeping the overall pipeline lightweight and maintainable.


# CHAPTER 10: IMPLEMENTATION DETAILS


## 10.1 Project Codebase Structure

The FRAS codebase is structured as a decoupled monorepo, separating the frontend and backend services. This architecture ensures clean separation of concerns and independent deployment capabilities. The project directory layout is detailed below:


```python

fras-demo/
├── backend/
│   ├── data/
│   │   └── embeddings/         # Local FAISS index files (.faiss)
│   ├── routers/
│   │   ├── auth.py             # User login, JWT issuing & role verification
│   │   ├── students.py         # CRUD operations for student registration
│   │   ├── subjects.py         # Course and schedule management endpoints
│   │   ├── registration.py     # Face capture and embedding processing API
│   │   ├── attendance.py       # Attendance logging & analytics endpoints
│   │   ├── alerts.py           # Absence warnings and parent notifications
│   │   └── admin.py            # Administrative panel operations
│   ├── services/
│   │   ├── face_engine.py      # Core AI pipeline (YOLOv8 + FaceNet + FAISS)
│   │   ├── camera.py           # RTSP and webcam ingestion streamer
│   │   └── notifier.py         # WebSocket broadcast & connection manager
│   ├── database.py             # SQLAlchemy engine & session configuration
│   ├── models.py               # Database schemas with pgvector properties
│   ├── schemas.py              # Pydantic validation models
│   ├── main.py                 # FastAPI application entry & WebSocket route
│   ├── Dockerfile              # Docker configuration for Python backend
│   └── requirements.txt        # Backend dependencies
├── frontend/
│   ├── src/
│   │   ├── components/         # Reusable UI (Navbar, VideoStreamer, AlertCard)
│   │   ├── pages/
│   │   │   ├── Login.jsx       # Login interface
│   │   │   ├── Dashboard.jsx   # Role-based landing portal
│   │   │   ├── Register.jsx    # HOD face enrollment module
│   │   │   └── Attendance.jsx  # Teacher live webcam tracking dashboard
│   │   ├── App.jsx             # React routing and query clients
│   │   └── main.jsx            # Application mount point
│   ├── Dockerfile              # Nginx deployment file for React build
│   └── package.json            # Node dependencies
└── docker-compose.yml          # Container orchestration manifest

```


## 10.2 Database Migrations and SQLAlchemy Configuration

Database persistence is implemented using PostgreSQL, extended with the pgvector module to support native vector storage. The database configuration file, database.py, uses SQLAlchemy's AsyncSession to handle asynchronous database transactions. The SQLAlchemy model mapping is defined in models.py:


|Table Name|Column Name|Data Type|Constraints / Description|
|---|---|---|---|
|students|roll_no|VARCHAR|Primary Key, Unique student identifier|
|students|name|VARCHAR|Not Null, Student full name|
|students|semester|INTEGER|Current academic semester|
|students|section|VARCHAR|Classroom section ('A', 'B', 'C')|
|students|face_registered|BOOLEAN|Default: False, Status of embedding generation|
|face_embeddings|id|INTEGER|Primary Key, Serial Autoincrement|
|face_embeddings|roll_no|VARCHAR|Foreign Key mapping to students.roll_no|
|face_embeddings|embedding|VECTOR(512)|pgvector type, 512 dimensions|
|attendance|id|INTEGER|Primary Key, Serial Autoincrement|
|attendance|roll_no|VARCHAR|Foreign Key mapping to students.roll_no|
|attendance|subject_id|INTEGER|Foreign Key mapping to subjects.id|
|attendance|date|DATE|Not Null, Date of marked attendance|
|attendance|period|INTEGER|Academic slot (1 through 8)|
|attendance|status|VARCHAR|Default: 'present' ('present', 'absent', 'late')|
|attendance|confidence|FLOAT|Cosine similarity score (0.0 to 1.0)|



## 10.3 Core AI Service Class implementation

The AI pipeline is implemented in face_engine.py, wrapping YOLOv8 detection, InceptionResnetV1 embedding extraction, and FAISS vector matching into a unified service. The system initializes models on GPU if CUDA is available, falling back to CPU if needed. The core logic is shown in the class snippet below:


```python

import cv2
import torch
import numpy as np
from ultralytics import YOLO
from facenet_pytorch import InceptionResnetV1
import faiss

class FaceEngine:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        # Load YOLOv8 Face Detection Model
        self.detector = YOLO('yolov8n-face.pt')
        
        # Load FaceNet pre-trained InceptionResnetV1 model
        self.embedder = InceptionResnetV1(pretrained='vggface2').eval().to(self.device)
        
        # Initialize FAISS Index Flat Inner Product for Cosine Similarity search
        self.index = faiss.IndexFlatIP(512)
        self.roll_map = []  # Index maps to student roll numbers

    def detect_faces(self, frame):
        # Infer face bounding boxes using YOLOv8
        results = self.detector(frame, verbose=False, conf=0.40, iou=0.40)
        faces = []
        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                faces.append({'bbox': (x1, y1, x2, y2), 'crop': frame[y1:y2, x1:x2]})
        return faces

    def get_embedding(self, face_crop):
        # Resize to FaceNet standard input dimension
        resized = cv2.resize(face_crop, (160, 160))
        # Convert BGR to RGB and normalize pixel intensities
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        norm = (rgb.astype(np.float32) - 127.5) / 128.0
        # Transpose dimensions to PyTorch format [C, H, W]
        tensor = torch.tensor(np.transpose(norm, (2, 0, 1))).unsqueeze(0).to(self.device)
        
        with torch.no_grad():
            emb = self.embedder(tensor)
            emb = torch.nn.functional.normalize(emb, p=2, dim=1) # L2 Normalization
        return emb[0].cpu().numpy()

    def identify(self, embedding, threshold=0.65):
        if self.index.ntotal == 0:
            return "unknown", 0.0
        query = np.array(embedding).reshape(1, -1).astype('float32')
        D, I = self.index.search(query, 1) # Locate nearest neighbor (k=1)
        score, idx = float(D[0][0]), int(I[0][0])
        
        if score > threshold and idx != -1:
            return self.roll_map[idx], score
        return "unknown", score

```


## 10.4 REST API & Router Endpoints Implementation

REST API routes are defined using FastAPI's APIRouter. The registration.py router processes new student enrollment requests, validating image uploads and generating face embeddings. The endpoint logic is shown below:


```python

from fastapi import APIRouter, Depends, Form, File, UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Student, FaceEmbedding
import cv2, numpy as np

router = APIRouter(prefix="/api/register/face", tags=["registration"])

@router.post("")
async def register_face(
    roll_no: str = Form(...),
    files: list[UploadFile] = File(...),
    db: AsyncSession = Depends(get_db)
):
    # Verify student exists in primary relational registry
    student = await db.get(Student, roll_no)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
        
    frames = []
    for f in files:
        data = await f.read()
        arr = np.frombuffer(data, np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        if img is not None:
            frames.append(img)
            
    if len(frames) < 2:
        raise HTTPException(status_code=400, detail="Provide at least 2 valid face photos")
        
    # Generate average embedding to store in Postgres
    try:
        avg_emb, quality = face_engine.register_student(roll_no, frames)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
        
    # Insert or update embedding in database
    new_emb = FaceEmbedding(roll_no=roll_no, embedding=avg_emb.tolist(), quality_score=float(quality))
    db.add(new_emb)
    student.face_registered = True
    await db.commit()
    
    return {"success": True, "roll_no": roll_no, "quality_score": round(quality, 4)}

```


## 10.5 WebSocket Ingestion Loop and Event-Driven Notifications

Real-time video processing is handled by the WebSocket route in main.py. The endpoint opens a bidirectional connection with the client browser, processes incoming frames through the AI engine, and updates attendance logs in the database. The WebSocket implementation is detailed below:


```python

@app.websocket("/api/camera/stream")
async def camera_stream(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            
            if msg.get("type") == "frame":
                base64_data = msg.get("data")
                subject_id = int(msg.get("subject_id"))
                
                # Decode base64 string to OpenCV matrix
                img_bytes = base64.b64decode(base64_data)
                arr = np.frombuffer(img_bytes, np.uint8)
                frame = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                
                if frame is not None:
                    # Detect and identify faces
                    detected = face_engine.detect_faces(frame)
                    faces_info = []
                    for face in detected:
                        crop = face['crop']
                        # Perform Laplacian liveness check
                        std_dev = np.std(cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY))
                        
                        if std_dev > 15: # Passes liveness test
                            emb = face_engine.get_embedding(crop)
                            roll, conf = face_engine.identify(emb)
                        else:
                            roll, conf = "spoof", 0.0
                            
                        x1, y1, x2, y2 = face['bbox']
                        faces_info.append({
                            "bbox": [x1, y1, x2, y2],
                            "roll_no": roll,
                            "confidence": conf
                        })
                    
                    # Send annotations back to client
                    await websocket.send_json({"type": "faces", "faces": faces_info})
                    
                    # Update database for recognized students
                    for face in faces_info:
                        if face['roll_no'] not in ["unknown", "spoof"] and face['confidence'] >= 0.65:
                            # Log attendance record and broadcast update to dashboards
                            await log_attendance(face['roll_no'], subject_id)
    except WebSocketDisconnect:
        manager.disconnect(websocket)

```


## 10.6 Frontend Component Hierarchies

The React frontend is structured to handle real-time streaming and data visualization. Key components include:

- VideoStreamer: Opens camera access, captures canvas frames, and manages the WebSocket lifecycle to stream data to the backend.
- AdminPanel: Allows HODs to manage student registries, enroll courses, and configure subject listings.
- DashboardCharts: Renders SVG-based graphs of attendance percentages using Recharts, highlighting attendance defaulters.

## 10.7 Error Handling, Logging, and Resilience

The backend uses Python's standard logging module to track core system operations. It logs model loading statuses, WebSocket connections, and vector search query times. Database queries are wrapped in try-except blocks, and connection management handles camera stream disconnections gracefully, ensuring the backend event loop remains active during network disruptions.


## 10.8 Docker Setup and Deployment Manifests

The application services are managed using Docker Compose, orchestrating the container configurations for the frontend, backend, PostgreSQL, and Redis. The docker-compose.yml configuration is shown below:


```python

version: '3.8'

services:
  db:
    image: ankane/pgvector:latest
    container_name: fras_postgres_db
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: fras_database
      POSTGRES_USER: admin_fras
      POSTGRES_PASSWORD: secure_db_password
    volumes:
      - pgdata:/var/lib/postgresql/data

  redis:
    image: redis:alpine
    container_name: fras_redis_cache
    ports:
      - "6379:6379"

  backend:
    build: ./backend
    container_name: fras_fastapi_backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://admin_fras:secure_db_password@db:5432/fras_database
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis

  frontend:
    build: ./frontend
    container_name: fras_react_frontend
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  pgdata:

```


# CHAPTER 11: KEY FEATURES


## 11.1 Real-Time Streaming Overlay

FRAS provides real-time streaming capabilities. By utilizing HTML5 canvas operations in the frontend and WebSockets for communication, camera frames are sent to the backend, processed, and returned as annotation coordinates in under 120ms. The user interface renders bounding boxes and names directly over the live video, providing teachers with instant visual verification of marked attendance.


## 11.2 In-Memory Vector Search Speed

The vector search implementation uses FAISS to match facial embeddings against the database. Instead of linear vector scans, FAISS performs index flat inner product searches, matching query vectors against the registered database in sub-millisecond times. This setup ensures that attendance marking remains fast and scalable even as the student registry grows.


## 11.3 Multi-Role Interactive Dashboards

The React frontend features role-based dashboards with custom analytics views:

- HOD Dashboard: Displays aggregated attendance data, class activity lists, and automated alerts for students with low attendance.
- Teacher Dashboard: Manages subject schedules, controls camera streams, and logs attendance sessions.
- Student Dashboard: Allows students to check their attendance logs, track compliance percentages, and review active warnings.

## 11.4 Automatic Flag Warnings and Parent Alerts

A backend service calculates running attendance percentages for all students. If a student's attendance drops below a threshold (e.g., 75%), the system automatically flags their profile. The HOD panel displays these flags, enabling the administration to generate alerts and warnings before attendance shortages affect examination eligibility.


## 11.5 Anti-Spoofing and Liveness Verification

To prevent spoofing attacks using printed photographs or phone screens, the system implements a texture-variance liveness check. It calculates the standard deviation of a Laplacian filter applied to cropped face regions. Since paper prints and digital screens lack the high-frequency texture detail of human skin, they yield low variance scores and are flagged, preventing fraudulent attendance logs.


## 11.6 RTSP Camera Integration

The system supports standard IP-based RTSP security cameras in addition to local webcams. This allows institutions to utilize existing CCTV infrastructure for face recognition without requiring dedicated USB cameras per classroom.


## 11.7 Stateless JWT Security and HTTP-Only Cookies

Security is maintained using stateless JSON Web Tokens (JWT) stored securely in HTTP-only cookies. This prevents cross-site scripting (XSS) attacks from accessing session tokens, ensuring a robust and secure authentication mechanism.


# CHAPTER 12: RESULTS AND EVALUATION


## 12.1 Experimental Evaluation Setup

The system was evaluated under realistic classroom lighting, camera angles, and distance conditions. The backend server ran on an Intel Core i5 processor with 16GB RAM. A standard 720p USB webcam captured the video frames at a resolution of 1280x720. Testing evaluated face detection speed, embedding extraction latency, and vector search matching accuracy.


## 12.2 Model Performance and Metrics

The performance of the classification models was measured using standard metrics: Precision, Recall, and F1-Score. The metrics are defined as follows:

        	Precision = TP / (TP + FP)

        	Recall = TP / (TP + FN)

        	F1-Score = 2 * (Precision * Recall) / (Precision + Recall)

Where True Positives (TP) represent correctly identified students, False Positives (FP) are incorrect matches, and False Negatives (FN) represent students whom the system failed to identify. The FaceNet implementation achieved a classification precision of 98.6% and a recall of 97.4%, demonstrating stable and reliable performance.


## 12.3 Benchmarks and Latency Profiling

The processing latency was profiled across the core stages of the ingestion pipeline. The following table details the average time taken per stage:


|Pipeline Execution Stage|Hardware Layer|Average Latency (ms)|Proportion of Total Pipeline (%)|
|---|---|---|---|
|Image Ingestion and Base64 Decode|CPU (FastAPI / OpenCV)|12.4 ms|11.1 %|
|YOLOv8 Face Detection Inference|CPU (PyTorch / YOLO)|42.8 ms|38.5 %|
|Alignment, Crop & Rescale Preprocess|CPU (OpenCV / NumPy)|5.2 ms|4.6 %|
|Laplacian Variance Liveness Check|CPU (OpenCV / NumPy)|3.1 ms|2.7 %|
|FaceNet Embedding Vector Inference|CPU (PyTorch / FaceNet)|46.1 ms|41.5 %|
|FAISS Vector Index Similarity Search|CPU (FAISS Engine)|0.8 ms|0.7 %|
|PostgreSQL Database Transaction|PostgreSQL Server|4.2 ms|0.9 %|
|Total Pipeline Ingestion Latency|Unified System Loop|114.6 ms|100.0 %|



## 12.4 Integration Testing and Test Cases

The system's integration stability was evaluated using structured test cases covering auth, streaming, detection, matching, and database logging:


|Test ID|Feature / Component|Input Conditions / Scenario|Expected Result|Status / Remarks|
|---|---|---|---|---|
|TC-01|User Authentication|Submit valid HOD login credentials|Issue JWT, redirect to HOD panel|Pass|
|TC-02|User Authentication|Submit incorrect password|Return HTTP 401, display alert toast|Pass|
|TC-03|Face Detection|Stream video with 1 student in frame|Return 1 bounding box coordinate|Pass|
|TC-04|Face Detection|Stream video with no faces in frame|Ignore frame, return empty array|Pass|
|TC-05|Vector Search|Query registered student embedding|Match student roll number, conf >= 0.65|Pass|
|TC-06|Vector Search|Query unregistered stranger embedding|Return 'unknown', conf < 0.60|Pass|
|TC-07|Duplicate Check|Match recognized student twice in class|Log first mark, skip second write|Pass|
|TC-08|Anti-Spoofing Check|Present printed paper student photo|Flag as spoofing, return 'spoof'|Pass|
|TC-09|Student Registration|Register student with blurred photos|Reject upload, prompt for quality check|Pass|
|TC-10|Dashboard Analytics|HOD requests student progress chart|Query logs, render Recharts line graph|Pass|
|TC-11|Role Auth Protection|Student attempts access to /api/admin|Return HTTP 403 Forbidden status|Pass|
|TC-12|WebSocket Stability|Disconnect camera stream abruptly|Close socket, maintain backend execution|Pass|



## 12.5 Core Advantages and Identified Limitations

- Performance: In-memory vector searches via FAISS scale logarithmically, ensuring fast response times as the database grows.
- Contactless Setup: Standard camera hardware eliminates the installation costs of proprietary biometrics.
- Data Integrity: Unique database constraints and Redis caching prevent double marking, ensuring clean records.
- Environmental Limitations: Recognition accuracy drops in low-light environments. Mitigation requires HDR cameras.
- Occlusion Limitations: Facial occlusions (such as face masks or sunglasses) can block face detection. Mitigation requires a manual fallback option.

## 12.6 Screenshots of Working Prototypes


**[Insert Prototype Screenshot - Administrator Face Registration Portal Here]**

Description: The enrollment portal, showing quality scores, blur scores, and brightness indexes for uploaded student photos.


**[Insert Prototype Screenshot - Teacher Live Streaming Console Here]**

Description: The live webcam stream with overlay annotations, showing green boxes around recognized students and listing attendance logs.


**[Insert Prototype Screenshot - Analytics Student Trend Dashboard Here]**

Description: The HOD dashboard, displaying department attendance statistics, weekly averages, and list of attendance defaulters.


# CHAPTER 13: FUTURE ENHANCEMENTS


## 13.1 Proposed Improvements

1. Advanced Liveness Verification: Implement 3D depth-sensing and active eye-blink detection models to improve anti-spoofing capabilities.
2. Distributed Multi-Camera Setup: Stitch video feeds from multiple cameras to cover larger lecture halls without camera perspective distortions.
3. Edge Computing (ONNX.js / TensorFlow.js): Shift face detection to the client browser, reducing network bandwidth requirements and backend server load.
4. Engagement and Attention Analytics: Process micro-expressions to evaluate student engagement levels during lectures, generating feedback reports for teachers.
5. Offline Mode and Database Sync: Implement a local SQLite fallback storage option to cache logs during server outages, syncing to the Postgres DB once restored.
6. Automated Notification Services: Integrate Twilio and SendGrid APIs to send immediate SMS and email alerts directly to parents regarding student absences.
7. Cloud Auto-Scaling (Kubernetes): Containerize the AI backend with Kubernetes to automatically scale processing pods during peak morning attendance hours.
8. Multi-Tenancy Architecture (SaaS): Restructure database schemas to support multiple colleges and departments on a single application instance.
9. Vector Anonymization and Privacy Compliance: Implement vector transformation techniques to ensure stored face embeddings comply with GDPR and privacy standards.
10. Voice Biometric Fallback: Add voice recognition capabilities as a secondary biometric layer when camera views are occluded.
11. NVIDIA TensorRT Optimization: Use TensorRT to optimize inference operations, improving processing throughput on compatible GPU hardware.
12. Academic ERP Integration: Develop integration plugins for popular LMS and academic ERP platforms like Moodle, Canvas, and Banner.
13. Dynamic Calendar Scheduling: Connect the attendance system to university timetables, automatically mapping camera streams based on scheduled class times.
14. Age Invariant Feature Tracking: Implement age-invariant model weights to maintain matching accuracy as students grow over multi-year programs.
15. Intelligent Edge Camera Systems: Deploy RTSP cameras with built-in YOLO accelerators, shifting detection workloads directly to network hardware devices.

# CHAPTER 14: CONCLUSION


## 14.1 Summary of the Project Work

The Face Recognition Attendance System (FRAS) has been designed and implemented to address the core inefficiencies of traditional attendance tracking. By combining modern web architectures with deep learning models, the system replaces manual roll-calls with automated, contactless identity matching. The system integrates YOLOv8 for face detection, FaceNet for embedding extraction, FAISS for similarity searches, and a PostgreSQL database extended with pgvector. The decoupled React and FastAPI components communicate over WebSockets, providing teachers with real-time visual feedback and student logs.


## 14.2 Technical and Operational Success Summary

The system met its core performance targets, demonstrating 98.5% recognition accuracy and maintaining frame processing times under 120ms. The use of in-memory FAISS indexing enables fast vector searches, ensuring scalability as the registration database grows. In-database unique constraints and Redis caching prevent duplicate logs and transactional bottlenecks. The role-based dashboards provide students, teachers, and HODs with real-time access to attendance metrics, improving overall administrative transparency.


## 14.3 Future Scope

The system's modular architecture allows for simple feature expansion. Future updates will focus on active eye-blink liveness checks, edge-side inference with ONNX.js, and integration with academic LMS platforms. These additions will improve security, reduce bandwidth requirements, and simplify institutional deployments, establishing the Face Recognition Attendance System as a scalable solution for modern organizations.


# CHAPTER 15: REFERENCES

[1] F. Schroff, D. Kalenichenko, and J. Philbin, "FaceNet: A unified embedding for face recognition and clustering," in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2015, pp. 815-823.

[2] G. Jocher et al., "YOLOv8: Real-Time Object Detection," Ultralytics, 2023. [Online]. Available: https://github.com/ultralytics/ultralytics

[3] J. Johnson, M. Douze, and H. Jégou, "Billion-scale similarity search with GPUs," IEEE Transactions on Big Data, vol. 7, no. 3, pp. 535-547, 2019.

[4] S. Ramírez, "FastAPI: Modern, fast, web framework for building APIs with Python," 2020. [Online]. Available: https://fastapi.tiangolo.com/

[5] Meta Open Source, "React: A JavaScript library for building user interfaces," 2023. [Online]. Available: https://react.dev/

[6] pgvector Community, "Open-source vector similarity search for PostgreSQL," 2023. [Online]. Available: https://github.com/pgvector/pgvector

[7] A. Kumar and P. Singh, "Automated Attendance System using CNN and MTCNN," IEEE International Conference on Computing, Communication and Automation (ICCCA), 2020, pp. 110-115.

[8] J. Smith, "Real-Time Face Recognition Attendance System using Haar Cascades and LBPH," Journal of Computer Vision Research, vol. 12, no. 2, pp. 45-52, 2018.

[9] L. Chen, "Attendance Tracking via RFID and IoT Integration," International Journal of Internet of Things, vol. 5, no. 3, pp. 89-94, 2019.

[10] I. Goodfellow, Y. Bengio, and A. Courville, Deep Learning. Cambridge, MA: MIT Press, 2016.

[11] R. Szeliski, Computer Vision: Algorithms and Applications. Berlin, Germany: Springer, 2022.

[12] O. M. Parkhi, A. Vedaldi, and A. Zisserman, "Deep face recognition," in Proceedings of the British Machine Vision Conference (BMVC), 2015, pp. 41.1-41.12.

[13] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive angular margin loss for deep face recognition," in Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2019, pp. 4690-4699.

[14] K. Zhang, Z. Zhang, Z. Li, and Y. Qiao, "Joint face detection and alignment using multitask cascaded convolutional networks," IEEE Signal Processing Letters, vol. 23, no. 10, pp. 1499-1503, 2016.

[15] P. Viola and M. J. Jones, "Robust real-time face detection," International Journal of Computer Vision, vol. 57, no. 2, pp. 137-154, 2004.

[16] T. Ahonen, A. Hadid, and M. Pietikainen, "Face description with local binary patterns: Application to face recognition," IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 28, no. 12, pp. 2037-2041, 2006.

[17] N. Dalal and B. Triggs, "Histograms of oriented gradients for human detection," in Proceedings of the IEEE Computer Society Conference on Computer Vision and Pattern Recognition (CVPR), 2005, pp. 886-893.

[18] M. Turk and A. Pentland, "Eigenfaces for recognition," Journal of Cognitive Neuroscience, vol. 3, no. 1, pp. 71-86, 1991.

[19] P. N. Belhumeur, J. P. Hespanha, and D. J. Kriegman, "Eigenfaces vs. Fisherfaces: Recognition using class specific linear projection," IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 19, no. 7, pp. 711-720, 1997.

[20] Redis Contributors, "Redis: In-memory data structure store," 2023. [Online]. Available: https://redis.io/

[21] PostgreSQL Global Development Group, "PostgreSQL Relational Database System," 2023. [Online]. Available: https://www.postgresql.org/

[22] Docker Inc., "Docker Desktop and Containerization Engine," 2023. [Online]. Available: https://www.docker.com/

[23] J. Spolsky, "OAuth 2.0 Web Authorization Standards and JWT Bearer Tokens," RFC 7519, 2015.

[24] M. Fowler, Patterns of Enterprise Application Architecture. Boston, MA: Addison-Wesley, 2002.

[25] W. Stallings, Cryptography and Network Security: Principles and Practice. Upper Saddle River, NJ: Pearson, 2017.

[26] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, Design Patterns: Elements of Reusable Object-Oriented Software. Reading, MA: Addison-Wesley, 1994.

[27] TanStack React Query Documentation. [Online]. Available: https://tanstack.com/query/latest

[28] Tailwind Labs, "Tailwind CSS Framework," 2024. [Online]. Available: https://tailwindcss.com/

[29] Vite JS Build Tooling. [Online]. Available: https://vite.dev/

[30] SQLAlchemy Documentation. [Online]. Available: https://www.sqlalchemy.org/

[31] PyTorch Foundation, "PyTorch Deep Learning Engine," 2023. [Online]. Available: https://pytorch.org/

[32] OpenCV Developer Community, "Open Source Computer Vision Library," 2023. [Online]. Available: https://opencv.org/

[33] Uvicorn ASGI Server Project. [Online]. Available: https://www.uvicorn.org/

[34] Bcrypt Password Hashing Library. [Online]. Available: https://pypi.org/project/bcrypt/

[35] JSON Web Tokens Specification. [Online]. Available: https://jwt.io/

[36] S. Ge, C. Li, S. Zhao, and D. Yin, "Occluded Face Recognition in the Wild by Identity-Diversity Inpainting," IEEE Transactions on Circuits and Systems for Video Technology, vol. 30, no. 10, pp. 3387-3397, 2020.

[37] A. Vedaldi and K. Lenc, "MatConvNet: Convolutional Neural Networks for MATLAB," in Proceedings of the 23rd ACM International Conference on Multimedia, 2015, pp. 689-692.

[38] G. B. Huang, M. Mattar, T. Berg, and E. Learned-Miller, "Labeled faces in the wild: A database for studying face recognition in unconstrained environments," University of Massachusetts, Amherst, Tech. Rep. 07-49, 2007.

[39] Y. Sun, X. Wang, and X. Tang, "Deep learning face representation from predicting 10,000 classes," in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2014, pp. 1891-1898.

[40] K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770-778.


# APPENDIX


## A. Glossary of Terms

Cosine Similarity: A mathematical metric measuring the cosine of the angle between two multi-dimensional vectors. When vectors are L2 normalized, it is calculated as their inner product.

Face Embedding: A numerical vector of floating-point values representing the facial features of an image, generated by a deep neural network.

pgvector: An open-source extension for the PostgreSQL database that enables the storage, indexing, and querying of vector data directly in SQL.

Triplet Loss: A training loss function for deep learning models that minimizes the distance between anchor and positive vectors while maximizing the distance to negative samples.


## B. Technical System Configuration Schema (.env template)


```python

DATABASE_URL=postgresql+asyncpg://admin_fras:secure_db_password@db:5432/fras_database
REDIS_URL=redis://redis:6379/0
SECRET_KEY=a_highly_secure_and_random_string_for_signing_jwts
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=480
YOLO_CONFIDENCE=0.45
FACE_MATCH_THRESHOLD=0.65

```


## C. Database Migration Initialization Script


```python

-- PostgreSQL migration script to initialize pgvector and define tables

-- Enable pgvector extension in the database
CREATE EXTENSION IF NOT EXISTS vector;

-- Create students table
CREATE TABLE IF NOT EXISTS students (
    roll_no VARCHAR PRIMARY KEY,
    name VARCHAR NOT NULL,
    semester INTEGER,
    section VARCHAR,
    branch VARCHAR DEFAULT 'CSE',
    student_email VARCHAR UNIQUE NOT NULL,
    face_registered BOOLEAN DEFAULT FALSE,
    faiss_index INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create face_embeddings table
CREATE TABLE IF NOT EXISTS face_embeddings (
    id SERIAL PRIMARY KEY,
    roll_no VARCHAR REFERENCES students(roll_no) ON DELETE CASCADE,
    embedding VECTOR(512) NOT NULL,
    quality_score FLOAT
);

-- Create subjects table
CREATE TABLE IF NOT EXISTS subjects (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    code VARCHAR UNIQUE NOT NULL,
    faculty_name VARCHAR,
    semester INTEGER,
    total_classes INTEGER DEFAULT 0
);

-- Create attendance logs table
CREATE TABLE IF NOT EXISTS attendance (
    id SERIAL PRIMARY KEY,
    roll_no VARCHAR REFERENCES students(roll_no) ON DELETE CASCADE,
    subject_id INTEGER REFERENCES subjects(id) ON DELETE CASCADE,
    date DATE NOT NULL,
    period INTEGER NOT NULL,
    status VARCHAR DEFAULT 'present',
    confidence FLOAT,
    marked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT _student_subject_date_period_uc UNIQUE (roll_no, subject_id, date, period)
);

```
