"""
=====================================================================
MATERIAL REPOSITORY (DEBUG + STABLE VERSION)
=====================================================================
"""

import sqlite3
from typing import List, Optional
from pathlib import Path

from core.materials.models import Material, MaterialPropertyPoint


# ================================================================
# 🔥 СТАБИЛЬНЫЙ ПУТЬ (ВАЖНО!)
# ================================================================

BASE_DIR = Path(__file__).resolve().parents[2]

# 👉 ВСЕГДА фиксируем абсолютный путь проекта
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "pnae.db"


# ================================================================
# DB INIT
# ================================================================

def init_db():
    print("[DB] init_db called")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS materials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            standard TEXT,
            notes TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS material_properties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            material_id INTEGER,
            temperature REAL,
            yield_strength REAL,
            ultimate_strength REAL,
            young_modulus REAL,
            poisson_ratio REAL,
            thermal_expansion REAL
        )
    """)

    conn.commit()
    conn.close()

    print("[DB] initialized at:", DB_PATH)


# ================================================================
# CONNECTION
# ================================================================

def get_connection():

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    init_db()

    print("[DB] connecting:", DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ================================================================
# REPOSITORY
# ================================================================

class MaterialRepository:

    # -------------------------
    def get_all_materials(self) -> List[Material]:

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT id, name, standard, notes FROM materials")

        rows = cur.fetchall()
        conn.close()

        return [
            Material(
                id=r["id"],
                name=r["name"],
                standard=r["standard"],
                notes=r["notes"],
                properties=[]
            )
            for r in rows
        ]

    # -------------------------
    def get_material(self, material_id: int) -> Optional[Material]:

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM materials WHERE id=?", (material_id,))
        row = cur.fetchone()

        if not row:
            conn.close()
            return None

        material = Material(
            id=row["id"],
            name=row["name"],
            standard=row["standard"],
            notes=row["notes"],
            properties=[]
        )

        cur.execute("""
            SELECT *
            FROM material_properties
            WHERE material_id=?
            ORDER BY temperature
        """, (material_id,))

        props = cur.fetchall()
        conn.close()

        for p in props:
            material.properties.append(
                MaterialPropertyPoint(
                    temperature=p["temperature"],
                    yield_strength=p["yield_strength"],
                    ultimate_strength=p["ultimate_strength"],
                    young_modulus=p["young_modulus"],
                    poisson_ratio=p["poisson_ratio"],
                    thermal_expansion=p["thermal_expansion"],
                )
            )

        return material

    # -------------------------
    def add_material(self, material: Material) -> int:

        print("[DB] ADD MATERIAL:", material.name)

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute("""
                INSERT INTO materials (name, standard, notes)
                VALUES (?, ?, ?)
            """, (
                material.name,
                material.standard,
                material.notes
            ))

            material_id = cur.lastrowid

            for p in material.properties:
                cur.execute("""
                    INSERT INTO material_properties (
                        material_id,
                        temperature,
                        yield_strength,
                        ultimate_strength,
                        young_modulus,
                        poisson_ratio,
                        thermal_expansion
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    material_id,
                    p.temperature,
                    p.yield_strength,
                    p.ultimate_strength,
                    p.young_modulus,
                    p.poisson_ratio,
                    p.thermal_expansion
                ))

            conn.commit()
            print("[DB] INSERT OK ID =", material_id)

            return material_id

        except Exception as e:
            print("[DB ERROR]", e)
            conn.rollback()
            raise

        finally:
            conn.close()

    # -------------------------
    def update_material(self, material: Material):

        print("[DB] UPDATE:", material.id)

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute("""
                UPDATE materials
                SET name=?, standard=?, notes=?
                WHERE id=?
            """, (
                material.name,
                material.standard,
                material.notes,
                material.id
            ))

            cur.execute("DELETE FROM material_properties WHERE material_id=?", (material.id,))

            for p in material.properties:
                cur.execute("""
                    INSERT INTO material_properties (
                        material_id,
                        temperature,
                        yield_strength,
                        ultimate_strength,
                        young_modulus,
                        poisson_ratio,
                        thermal_expansion
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    material.id,
                    p.temperature,
                    p.yield_strength,
                    p.ultimate_strength,
                    p.young_modulus,
                    p.poisson_ratio,
                    p.thermal_expansion
                ))

            conn.commit()
            print("[DB] UPDATE OK")

        except Exception as e:
            print("[DB ERROR]", e)
            conn.rollback()
            raise

        finally:
            conn.close()

    # -------------------------
    def delete_material(self, material_id: int):

        print("[DB] DELETE:", material_id)

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("DELETE FROM material_properties WHERE material_id=?", (material_id,))
        cur.execute("DELETE FROM materials WHERE id=?", (material_id,))

        conn.commit()
        conn.close()