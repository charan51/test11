import { Component, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule, FormGroup, FormBuilder, Validators } from '@angular/forms';

@Component({
  selector: 'app-registration-form',
  standalone: true,
  imports: [CommonModule, FormsModule, ReactiveFormsModule],
  template: `
    <form [formGroup]="registrationForm" (ngSubmit)="onSubmit()" class="space-y-4">
      <div>
        <label for="username" class="block text-sm font-medium">Username</label>
        <input id="username" formControlName="username" type="text" class="mt-1 block w-full" />
        <div *ngIf="registrationForm.get('username').invalid && registrationForm.get('username').touched" class="text-red-500 text-sm">
          Username is required.
        </div>
      </div>
      <div>
        <label for="email" class="block text-sm font-medium">Email</label>
        <input id="email" formControlName="email" type="email" class="mt-1 block w-full" />
        <div *ngIf="registrationForm.get('email').invalid && registrationForm.get('email').touched" class="text-red-500 text-sm">
          Valid email is required.
        </div>
      </div>
      <div>
        <label for="password" class="block text-sm font-medium">Password</label>
        <input id="password" formControlName="password" type="password" class="mt-1 block w-full" />
        <div *ngIf="registrationForm.get('password').invalid && registrationForm.get('password').touched" class="text-red-500 text-sm">
          Password is required.
        </div>
      </div>
      <div>
        <label for="confirmPassword" class="block text-sm font-medium">Confirm Password</label>
        <input id="confirmPassword" formControlName="confirmPassword" type="password" class="mt-1 block w-full" />
        <div *ngIf="registrationForm.get('confirmPassword').invalid && registrationForm.get('confirmPassword').touched" class="text-red-500 text-sm">
          Confirmation does not match password.
        </div>
      </div>
      <button type="submit" class="bg-blue-500 text-white px-4 py-2 rounded" [disabled]="registrationForm.invalid">Register</button>
    </form>
  `,
  styles: [`
    :host { display: block; }
  `]
})
export class RegistrationFormComponent {
  @Output() formSubmit = new EventEmitter<any>();

  registrationForm: FormGroup;

  constructor(private fb: FormBuilder) {
    this.registrationForm = this.fb.group({
      username: ['', Validators.required],
      email: ['', [Validators.required, Validators.email]],
      password: ['', Validators.required],
      confirmPassword: ['', Validators.required]
    }, { validators: this.passwordMatchValidator });
  }

  passwordMatchValidator(group: FormGroup) {
    const password = group.get('password').value;
    const confirmPassword = group.get('confirmPassword').value;
    return password === confirmPassword ? null : { notMatching: true };
  }

  onSubmit() {
    if (this.registrationForm.valid) {
      this.formSubmit.emit(this.registrationForm.value);
    }
  }
}
