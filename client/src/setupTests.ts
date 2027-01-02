import { server } from './mocks/server';
import { vi, beforeAll, afterEach, afterAll } from 'vitest';

import type { PasswordAuthCredentials } from './types';
import { AuthGrantType } from './types';

vi.mock('$env/static/public', () => ({
  PUBLIC_APP_SERVER: 'http://localhost:3000'
}));

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

const DUMMY_USER: PasswordAuthCredentials = {
  grant_type: AuthGrantType.PASSWORD,
  username: 'username',
  password: 'password'
};

const DUMMY_TOKEN = 'TOKEN_STRING_1234567890';

export { DUMMY_USER, DUMMY_TOKEN };
