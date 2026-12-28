import { Component } from '@angular/core';
import { TarjetaCurso } from '../tarjeta-curso/tarjeta-curso';
import { FormularioCurso } from '../formulario-curso/formulario-curso';

@Component({
  selector: 'app-lista-cursos',
  standalone: true,
  imports: [TarjetaCurso, FormularioCurso],
  templateUrl: './lista-cursos.html',
  styleUrl: './lista-cursos.css'
})
export class ListaCursos {

  cursos = [
    { id: 1, nombre: 'Angular', docente: 'Carlos Pérez', cupos: 5, icono: '🅰️' },
    { id: 2, nombre: 'Python', docente: 'María López', cupos: 3, icono: '🐍' },
    { id: 3, nombre: 'Java', docente: 'Pedro Ruiz', cupos: 4, icono: '☕' },
    { id: 4, nombre: 'JavaScript', docente: 'Ana Torres', cupos: 2, icono: '💛' },
    { id: 5, nombre: 'Bases de datos', docente: 'Luis Gómez', cupos: 0, icono: '🗄️' },
    { id: 6, nombre: 'HTML y CSS', docente: 'Sofía Castro', cupos: 6, icono: '🌐' }
  ];

  inscribirse(curso: any) {
    if (curso.cupos > 0) {
      curso.cupos--;
    }
  }

  agregarCurso(curso: any) {
    curso.id = Date.now();
    curso.icono = '📚';
    this.cursos.push(curso);
  }

  eliminarCurso(id: number) {
    this.cursos = this.cursos.filter(curso => curso.id !== id);
  }

}