import { Component, Output, EventEmitter } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-formulario-curso',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './formulario-curso.html',
  styleUrl: './formulario-curso.css'
})
export class FormularioCurso {

  nombre = '';
  docente = '';
  cupos: number | null = null;

  @Output() cursoCreado = new EventEmitter<any>();

  guardarCurso() {
    if (
      this.nombre.trim() &&
      this.docente.trim() &&
      this.cupos !== null &&
      this.cupos >= 1
    ) {
      this.cursoCreado.emit({
        nombre: this.nombre,
        docente: this.docente,
        cupos: this.cupos
      });

      this.nombre = '';
      this.docente = '';
      this.cupos = null;
    }
  }
}