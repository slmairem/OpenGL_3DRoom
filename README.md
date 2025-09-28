# Walkable 3D Room – PyOpenGL Project

## Project Overview
This project is an **interactive 3D room simulation** developed with **PyOpenGL**.  
It allows the user to **walk around inside a virtual room** filled with furniture, decorations, and household objects.  
The goal is to practice **3D modeling, hierarchical transformations, and camera navigation**.

---

## Features

### Room Structure
- Floor with a **carpet** in the center  
- **Walls** with window and door  
- **Ceiling** with a light bulb and decorative Victorian star  

### Furniture & Objects
- **Sofas**: one along the side wall, another facing the TV  
- **Dining table with chairs**  
- **TV & TV unit** with side speakers  
- **Shelf** with multiple levels  
- **Cabinets** and **picture frames**  
- **Curtains** by the window  
- **Mirror** on the wall  
- **Potted plants** for decoration  

---

## Navigation Controls
- `↑` → Move forward  
- `↓` → Move backward  
- `←` → Rotate view left  
- `→` → Rotate view right  

The camera simulates a **first-person walking experience** to explore the environment.

---

## Technical Details
- Implemented using **PyOpenGL** (`OpenGL.GL`, `OpenGL.GLU`, `OpenGL.GLUT`)  
- Built with **primitive objects**: cube, sphere, cone, cylinder, disk  
- Applied transformations: `translate`, `scale`, `rotate`  
- Configurable **room dimensions** via constants (`ROOM_WIDTH`, `ROOM_HEIGHT`, `ROOM_DEPTH`)  
- Basic **lighting and shading** for realism  

---
<img width="700" alt="Screenshot 2025-09-28 194237" src="https://github.com/user-attachments/assets/28db3733-5b49-46f0-83b5-75d0fb921d64" />
<img width="700" alt="Screenshot 2025-09-28 194249" src="https://github.com/user-attachments/assets/1d57252b-4d27-473f-8338-528c0b792e65" />
<img width="700" alt="Screenshot 2025-09-28 194300" src="https://github.com/user-attachments/assets/f59bfb78-5d50-428d-a1a4-a66510f960b8" />

