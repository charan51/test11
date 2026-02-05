import { Injectable, inject } from '@angular/core';
import { ApiService } from '@core/services/api.service';
import { UserRegistration } from './models/userregistration.model';

@Injectable({ providedIn: 'root' })
export class UserRegistrationService {
  private api = inject(ApiService);
  private basePath = '/api/userregistration';
  
  getAll() {
    return this.api.get<UserRegistration[]>(this.basePath);
  }
  
  getById(id: string) {
    return this.api.get<UserRegistration>(`${this.basePath}/${id}`);
  }
  
  create(data: UserRegistration) {
    return this.api.post<UserRegistration>(this.basePath, data);
  }
  
  update(id: string, data: UserRegistration) {
    return this.api.put<UserRegistration>(`${this.basePath}/${id}`, data);
  }
  
  delete(id: string) {
    return this.api.delete<void>(`${this.basePath}/${id}`);
  }
}
